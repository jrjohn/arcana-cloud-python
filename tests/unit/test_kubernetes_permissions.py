"""The application never calls the Kubernetes API, so its pods get no rights and no token there."""
import pathlib

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[2]
GRANTS = {'Role', 'RoleBinding', 'ClusterRole', 'ClusterRoleBinding'}


def shipped(kinds: set[str]) -> dict[str, dict]:
    found = {}
    for folder in ('k8s', 'deployment/kubernetes'):
        for path in sorted((ROOT / folder).rglob('*.yaml')):
            for document in yaml.safe_load_all(path.read_text(encoding='utf-8')):
                if document and document.get('kind') in kinds:
                    found[f"{path.name}:{document['metadata']['name']}"] = document
    return found


def test_no_manifest_grants_rights_on_the_kubernetes_api():
    assert shipped(GRANTS) == {}


def test_no_pod_gets_an_api_token():
    accounts = {document['metadata']['name']: document for document in shipped({'ServiceAccount'}).values()}
    pods = {name: document['spec']['template']['spec']
            for name, document in shipped({'Deployment', 'StatefulSet', 'Job'}).items()}
    assert len(pods) >= 5
    for name, pod in pods.items():
        account = accounts.get(pod.get('serviceAccountName'), {})
        mounted = pod.get('automountServiceAccountToken', account.get('automountServiceAccountToken', True))
        assert mounted is False, name


def test_the_application_has_no_kubernetes_client():
    requirements = (ROOT / 'requirements.txt').read_text(encoding='utf-8').lower()
    assert 'kubernetes' not in requirements
    sources = [path for path in (ROOT / 'app').rglob('*.py') if 'kubernetes' in path.read_text(encoding='utf-8').lower()]
    assert sources == []
