"""Regression tests: internal layer endpoints require service-to-service authentication."""
from unittest.mock import MagicMock, patch

import pytest

from app import create_app
from app.decorators.internal_auth_decorators import (
    INTERNAL_TOKEN_HEADER,
    InternalAuthConfigError,
    internal_auth_headers,
)

VALID_TOKEN = 'x' * 48
INTERNAL_USERS = '/internal/users'
REPOSITORY_USERS = '/repository/users'


def _make_app(monkeypatch, layer, token=VALID_TOKEN, protocol=None):
    monkeypatch.setenv('DEPLOYMENT_LAYER', layer)
    if protocol:
        monkeypatch.setenv('COMMUNICATION_PROTOCOL', protocol)
    else:
        monkeypatch.delenv('COMMUNICATION_PROTOCOL', raising=False)
    if token is None:
        monkeypatch.delenv('INTERNAL_API_TOKEN', raising=False)
    else:
        monkeypatch.setenv('INTERNAL_API_TOKEN', token)
    return create_app('testing')


@pytest.mark.parametrize('path', [
    INTERNAL_USERS, '/internal/users/1', '/internal/auth/validate-token', REPOSITORY_USERS,
])
@pytest.mark.parametrize('method', ['get', 'post', 'put', 'delete'])
def test_monolithic_public_port_has_no_internal_routes(monkeypatch, path, method):
    app = _make_app(monkeypatch, 'monolithic')
    resp = getattr(app.test_client(), method)(path, headers={INTERNAL_TOKEN_HEADER: VALID_TOKEN})
    assert resp.status_code == 404


def test_controller_layer_has_no_internal_routes(monkeypatch):
    app = _make_app(monkeypatch, 'controller')
    assert app.test_client().get(INTERNAL_USERS).status_code == 404


def test_monolithic_does_not_need_secret(monkeypatch):
    app = _make_app(monkeypatch, 'monolithic', token=None)
    assert app.test_client().get('/health').status_code == 200


@pytest.mark.parametrize('layer', ['service', 'repository'])
@pytest.mark.parametrize('token', [None, '', 'too-short'])
def test_internal_layer_refuses_to_start_without_usable_secret(monkeypatch, layer, token):
    with pytest.raises(InternalAuthConfigError):
        _make_app(monkeypatch, layer, token=token)


def test_grpc_mode_registers_no_http_internal_routes(monkeypatch):
    app = _make_app(monkeypatch, 'service', token=None, protocol='grpc')
    assert app.test_client().get(INTERNAL_USERS).status_code == 404


@pytest.mark.parametrize('layer,path', [('service', INTERNAL_USERS), ('repository', REPOSITORY_USERS)])
def test_missing_secret_is_401(monkeypatch, layer, path):
    app = _make_app(monkeypatch, layer)
    assert app.test_client().get(path).status_code == 401


@pytest.mark.parametrize('layer,path', [('service', INTERNAL_USERS), ('repository', REPOSITORY_USERS)])
def test_wrong_secret_is_403(monkeypatch, layer, path):
    app = _make_app(monkeypatch, layer)
    resp = app.test_client().get(path, headers={INTERNAL_TOKEN_HEADER: 'y' * 48})
    assert resp.status_code == 403


def test_service_layer_valid_secret_reaches_handler(monkeypatch):
    app = _make_app(monkeypatch, 'service')
    service = MagicMock()
    service.getUsers.return_value = {'items': [], 'total': 0}
    with patch('app.services.routes.user_service_routes.get_user_service', return_value=service):
        resp = app.test_client().get(INTERNAL_USERS, headers={INTERNAL_TOKEN_HEADER: VALID_TOKEN})
    assert resp.status_code == 200
    service.getUsers.assert_called_once()


def test_repository_layer_valid_secret_reaches_handler(monkeypatch):
    app = _make_app(monkeypatch, 'repository')
    repo = MagicMock()
    repo.count.return_value = 7
    with patch('app.repositories.routes.user_repository_routes.get_user_repository',
               return_value=repo):
        resp = app.test_client().get(f'{REPOSITORY_USERS}/count',
                                     headers={INTERNAL_TOKEN_HEADER: VALID_TOKEN})
    assert resp.status_code == 200
    assert resp.get_json()['data']['count'] == 7


def test_only_authenticated_internal_calls_skip_rate_limit(monkeypatch):
    _make_app(monkeypatch, 'service')
    from app.decorators.internal_auth_decorators import is_authenticated_internal_request
    from app.extensions import limiter
    assert is_authenticated_internal_request in limiter._request_filters


def test_client_headers_carry_secret(monkeypatch):
    monkeypatch.setenv('INTERNAL_API_TOKEN', VALID_TOKEN)
    assert internal_auth_headers() == {INTERNAL_TOKEN_HEADER: VALID_TOKEN}
    monkeypatch.delenv('INTERNAL_API_TOKEN')
    assert internal_auth_headers() == {}


def test_example_internal_token_is_refused(monkeypatch):
    with pytest.raises(InternalAuthConfigError, match='example value'):
        _make_app(monkeypatch, 'service', token='<replace-with-random-secret-min-32-chars>')
