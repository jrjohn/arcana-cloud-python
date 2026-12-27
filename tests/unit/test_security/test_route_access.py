"""
Who may call which route, checked on the application create_app() builds.

Only the auth service (who the token belongs to) and the user service (the work
behind the route) are replaced, so taking a decorator off a route turns these red.
"""
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

import pytest

from app import create_app
from app.models.user import UserRole

ME, SOMEONE_ELSE = 7, 8
PUBLIC, SIGNED_IN, OWNER, OWNER_OR_ADMIN, ADMIN = 'public', 'signed in', 'owner', 'owner or admin', 'admin'

NEW_USER = {'username': 'newuser', 'email': 'new@example.com', 'password': 'Passw0rd!x'}
PASSWORDS = {'old_password': 'Passw0rd!x', 'new_password': 'Passw0rd!y'}

# (method, path) -> who may call it, and a body the route accepts
ROUTES = {
    ('POST', '/api/v1/auth/register'): (PUBLIC, None),
    ('POST', '/api/v1/auth/login'): (PUBLIC, None),
    ('POST', '/api/v1/auth/refresh'): (PUBLIC, None),
    ('POST', '/api/v1/auth/logout'): (SIGNED_IN, None),
    ('GET', '/api/v1/auth/me'): (SIGNED_IN, None),
    ('GET', '/api/v1/auth/tokens'): (SIGNED_IN, None),
    ('POST', '/api/v1/auth/tokens/revoke-all'): (SIGNED_IN, None),
    ('GET', '/api/v1/users'): (ADMIN, None),
    ('POST', '/api/v1/users'): (ADMIN, NEW_USER),
    ('GET', '/api/v1/users/<int:user_id>'): (OWNER_OR_ADMIN, None),
    ('PUT', '/api/v1/users/<int:user_id>'): (OWNER_OR_ADMIN, {'first_name': 'New'}),
    ('DELETE', '/api/v1/users/<int:user_id>'): (ADMIN, None),
    ('PUT', '/api/v1/users/<int:user_id>/password'): (OWNER, PASSWORDS),
    ('POST', '/api/v1/users/<int:user_id>/verify'): (ADMIN, None),
    ('PUT', '/api/v1/users/<int:user_id>/status'): (ADMIN, {'status': 'inactive'}),
}


def _routes(*access):
    return [pytest.param(method, path, body, id=f'{method} {path}')
            for (method, path), (who, body) in ROUTES.items() if who in access]


@pytest.fixture(scope='module')
def application():
    return create_app('testing')


@pytest.fixture
def call(application):
    """call(role, method, path, body) -> (status, user service), signed in as user ME."""
    user_service = MagicMock()
    user_service.get_users.return_value = {
        'items': [], 'pagination': {'page': 1, 'per_page': 20, 'total': 0}}
    for name in ('create_user', 'get_user_by_id', 'update_user', 'verify_user', 'update_user_status'):
        getattr(user_service, name).return_value = {'id': ME}
    auth_service = MagicMock()

    def send(role, method, path, body=None, user_id=SOMEONE_ELSE):
        auth_service.validateToken.return_value = SimpleNamespace(id=ME, role=role)
        headers = {'Authorization': 'Bearer token'} if role else {}
        response = application.test_client().open(
            path.replace('<int:user_id>', str(user_id)), method=method, json=body, headers=headers)
        return response.status_code, user_service

    with patch('app.di_container.get_auth_service', return_value=auth_service), \
         patch('app.controllers.user_controller.get_service_communication', return_value=user_service):
        yield send


def test_every_api_route_is_listed_here(application):
    served = {(method, rule.rule)
              for rule in application.url_map.iter_rules() if rule.rule.startswith('/api/')
              for method in rule.methods - {'HEAD', 'OPTIONS'}}
    assert served == set(ROUTES), 'say in ROUTES who may call a new route'


@pytest.mark.parametrize('method,path,body', _routes(SIGNED_IN, OWNER, OWNER_OR_ADMIN, ADMIN))
def test_without_a_token_401(call, method, path, body):
    status, user_service = call(None, method, path, body)
    assert status == 401
    assert user_service.mock_calls == []


@pytest.mark.parametrize('role', [UserRole.USER, UserRole.GUEST])
@pytest.mark.parametrize('method,path,body', _routes(ADMIN))
def test_admin_routes_refuse_everyone_else(call, method, path, body, role):
    # Also for the caller's own id: owning the account does not make it an admin route's exception.
    for user_id in (ME, SOMEONE_ELSE):
        status, user_service = call(role, method, path, body, user_id)
        assert status == 403
        assert user_service.mock_calls == []


@pytest.mark.parametrize('method,path,body', _routes(ADMIN, OWNER_OR_ADMIN))
def test_an_admin_gets_through(call, method, path, body):
    status, user_service = call(UserRole.ADMIN, method, path, body)
    assert status in (200, 201)
    assert len(user_service.mock_calls) == 1


@pytest.mark.parametrize('method,path,body', _routes(OWNER, OWNER_OR_ADMIN))
def test_owner_routes_serve_the_owner_and_refuse_other_users(call, method, path, body):
    status, user_service = call(UserRole.USER, method, path, body, SOMEONE_ELSE)
    assert status == 403
    assert user_service.mock_calls == []

    status, user_service = call(UserRole.USER, method, path, body, ME)
    assert status == 200
    assert len(user_service.mock_calls) == 1


@pytest.mark.parametrize('method,path,body', _routes(OWNER))
def test_owner_only_routes_refuse_an_admin(call, method, path, body):
    status, user_service = call(UserRole.ADMIN, method, path, body)
    assert status == 403
    assert user_service.mock_calls == []
