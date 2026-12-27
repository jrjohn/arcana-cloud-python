"""The proxies in front of the application must not open CORS wider than the application does."""
import pathlib
import re

import pytest
import yaml

ROOT = pathlib.Path(__file__).resolve().parents[2]
PREFIX = 'nginx.ingress.kubernetes.io/'


def cors_headers(nginx_config: str) -> list[str]:
    code = re.sub(r'#.*', '', nginx_config)
    return re.findall(r'(?:add_header|more_set_headers)\s+[\'"]?(Access-Control-[\w-]+)', code)


def allows_credentials_from_anywhere(annotations: dict) -> bool:
    """ingress-nginx defaults: origin "*", credentials "true"."""
    if annotations.get(f'{PREFIX}enable-cors') != 'true':
        return False
    origins = annotations.get(f'{PREFIX}cors-allow-origin', '*').split(',')
    credentials = annotations.get(f'{PREFIX}cors-allow-credentials', 'true')
    return credentials != 'false' and '*' in [origin.strip() for origin in origins]


def shipped_ingresses() -> dict[str, dict]:
    found = {}
    for path in sorted((ROOT / 'k8s').glob('*.yaml')):
        for document in yaml.safe_load_all(path.read_text(encoding='utf-8')):
            if document and document.get('kind') == 'Ingress':
                found[f"{path.name}:{document['metadata']['name']}"] = document['metadata'].get('annotations', {})
    return found


def test_nginx_leaves_cors_to_the_application():
    configs = sorted((ROOT / 'nginx').glob('*.conf'))
    assert configs
    for path in configs:
        text = path.read_text(encoding='utf-8')
        assert cors_headers(text) == [], path.name
        assert "$request_method = 'OPTIONS'" not in text, f'{path.name} answers preflights itself'


def test_no_ingress_allows_credentials_from_any_origin():
    ingresses = shipped_ingresses()
    assert len(ingresses) >= 2
    assert [name for name, notes in ingresses.items() if allows_credentials_from_anywhere(notes)] == []


def test_the_nginx_check_sees_a_reflected_origin():
    assert cors_headers('add_header Access-Control-Allow-Origin $http_origin always;')
    assert not cors_headers('# add_header Access-Control-Allow-Origin *;\nadd_header X-Frame-Options "DENY";')


@pytest.mark.parametrize('annotations,wrong', [
    ({}, False),
    ({'enable-cors': 'true'}, True),  # both defaults
    ({'enable-cors': 'true', 'cors-allow-origin': '*', 'cors-allow-credentials': 'true'}, True),
    ({'enable-cors': 'true', 'cors-allow-credentials': 'false'}, False),
    ({'enable-cors': 'true', 'cors-allow-origin': 'https://app.example.com'}, False),
])
def test_the_ingress_check_knows_the_defaults(annotations, wrong):
    assert allows_credentials_from_anywhere({PREFIX + k: v for k, v in annotations.items()}) is wrong
