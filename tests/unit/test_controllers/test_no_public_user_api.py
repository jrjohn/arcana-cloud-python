"""
Regression: the unauthenticated /api/public/users API exposed every account
(anonymous GET leaked e-mail, anonymous PUT/POST/DELETE changed users). Nothing
called it, so it was removed. Anonymous requests must not reach any user data.
"""
import pytest

USER_ID = 1


@pytest.fixture(scope='module')
def client():
    from app import create_app
    a = create_app('testing')
    a.config['TESTING'] = True
    return a.test_client()


@pytest.mark.parametrize('method,path', [
    ('GET', '/api/public/users'),
    ('GET', f'/api/public/users/{USER_ID}'),
    ('POST', '/api/public/users'),
    ('PUT', f'/api/public/users/{USER_ID}'),
    ('PATCH', f'/api/public/users/{USER_ID}'),
    ('DELETE', f'/api/public/users/{USER_ID}'),
])
def test_public_user_api_is_gone(client, method, path):
    resp = client.open(path, method=method, json={'first_name': 'pwned'})
    assert resp.status_code == 404


def test_openapi_does_not_document_public_user_api(client):
    spec = client.get('/api-docs/openapi.json').get_json()
    assert not [p for p in spec['paths'] if p.startswith('/api/public/')]
