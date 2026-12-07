"""
OpenAPI Controller Unit Tests
GET /api-docs/openapi.json is served without auth and lists the public REST routes.
"""
import pytest

DOC_URL = '/api-docs/openapi.json'


@pytest.fixture(scope='module')
def app():
    from app import create_app
    a = create_app('testing')
    a.config['TESTING'] = True
    return a


@pytest.fixture
def doc(app):
    resp = app.test_client().get(DOC_URL)
    assert resp.status_code == 200
    return resp.get_json()


def test_served_without_auth_as_openapi3(doc):
    assert doc['openapi'].startswith('3.')
    assert doc['components']['securitySchemes']['bearerAuth']['scheme'] == 'bearer'


@pytest.mark.parametrize('path,method', [
    ('/api/v1/auth/register', 'post'),
    ('/api/v1/auth/login', 'post'),
    ('/api/v1/auth/refresh', 'post'),
    ('/api/v1/auth/me', 'get'),
    ('/api/v1/users', 'get'),
    ('/api/v1/users', 'post'),
    ('/api/v1/users/{user_id}', 'get'),
    ('/api/v1/users/{user_id}', 'put'),
    ('/api/v1/users/{user_id}', 'delete'),
    ('/api/v1/users/{user_id}/password', 'put'),
    ('/api/v1/users/{user_id}/status', 'put'),
    ('/api/public/users', 'get'),
    ('/api/public/users/{user_id}', 'patch'),
])
def test_lists_main_routes(doc, path, method):
    assert method in doc['paths'][path]


def test_request_bodies_come_from_marshmallow_schemas(doc):
    body = doc['paths']['/api/v1/auth/register']['post']['requestBody']
    ref = body['content']['application/json']['schema']['$ref']
    schema = doc['components']['schemas'][ref.rsplit('/', 1)[-1]]
    assert {'username', 'email', 'password'} <= set(schema['properties'])
    status = doc['paths']['/api/v1/users/{user_id}/status']['put']
    assert 'requestBody' in status


def test_path_params_and_security(doc):
    op = doc['paths']['/api/v1/users/{user_id}']['get']
    assert op['parameters'][0] == {
        'name': 'user_id', 'in': 'path', 'required': True, 'schema': {'type': 'integer'}}
    assert op['security'] == [{'bearerAuth': []}]
    assert 'security' not in doc['paths']['/api/v1/auth/login']['post']


def test_internal_routes_are_not_documented(doc):
    assert not [p for p in doc['paths'] if p.startswith(('/internal', '/repository', '/health'))]
