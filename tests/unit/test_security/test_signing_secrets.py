"""The application starts only with usable signing secrets, and signs with JWT_SECRET_KEY."""
import pathlib
import re

import jwt
import pytest
import yaml

from app import create_app
from app.config import DevelopmentConfig, ProductionConfig, TestingConfig, config_map
from app.di_container import get_container
from app.models.user import User, UserRole
from app.utils.signing_secrets import SigningSecretError, apply_signing_secrets, check_secret

ROOT = pathlib.Path(__file__).resolve().parents[3]
FLASK_VALUE = 'unit-test-flask-value-0123456789abc'
SIGNING_VALUE = 'unit-test-signing-value-0123456789'

# Every example value this repository has ever shipped in code, compose files or guides
PUBLISHED = [
    'dev-secret-key-change-in-production', 'dev-secret-key', 'change-this-in-production',
    'change-me', 'jwt-secret-key', 'your-jwt-secret', 'your-secret-key-here',
    'your-jwt-secret-here', 'your-secret-key', 'your-jwt-key', 'dev-jwt-secret',
    'test-secret-key', 'test-jwt-secret', 'ci-secret-key', 'ci-secret-key-minimum-32-characters',
    '<replace-with-random-secret-min-32-chars>', '${JWT_SECRET_KEY}',
    'DEV-SECRET-KEY-CHANGE-IN-PRODUCTION',
]


@pytest.mark.parametrize('value', [None, '', ' ' * 40])
def test_missing_value_is_refused(value):
    with pytest.raises(SigningSecretError, match='JWT_SECRET_KEY is required'):
        check_secret('JWT_SECRET_KEY', value)


@pytest.mark.parametrize('value', PUBLISHED)
def test_published_value_is_refused_without_printing_it(value):
    with pytest.raises(SigningSecretError) as error:
        check_secret('THE_SETTING', value)
    assert value not in str(error.value)


@pytest.mark.parametrize('value', [v for v in PUBLISHED if len(v) >= 32])
def test_long_published_value_is_named_an_example(value):
    with pytest.raises(SigningSecretError, match='example value'):
        check_secret('JWT_SECRET_KEY', value)


def test_length_limit_is_32_characters():
    with pytest.raises(SigningSecretError, match='too short') as error:
        check_secret('JWT_SECRET_KEY', 'a' * 31)
    assert 'a' * 31 not in str(error.value)
    assert check_secret('JWT_SECRET_KEY', 'a' * 32) == 'a' * 32


@pytest.fixture
def start(monkeypatch):
    """Start the application with the given settings, as the environment would provide them."""
    get_container()._instances.pop('auth_service', None)

    def _start(config_name, flask_env, secret_key, jwt_secret_key):
        if flask_env is None:
            monkeypatch.delenv('FLASK_ENV', raising=False)
        else:
            monkeypatch.setenv('FLASK_ENV', flask_env)
        overrides = {
            'SECRET_KEY': secret_key, 'JWT_SECRET_KEY': jwt_secret_key,
            'SQLALCHEMY_DATABASE_URI': 'sqlite://', 'RATELIMIT_ENABLED': False,
        }
        base = config_map.get(config_name, config_map['default'])
        monkeypatch.setitem(config_map, config_name, type('StartConfig', (base,), overrides))
        return create_app(config_name)

    yield _start
    get_container()._instances.pop('auth_service', None)


def _signed_token():
    user = User(username='user', email='user@example.com', password='TestPass123')
    user.id = 7
    user.role = UserRole.USER
    return get_container().get('auth_service')._generate_jwt_token(user)


@pytest.mark.parametrize('config_name, flask_env', [
    ('production', 'production'),
    ('staging', 'staging'),
    ('development', None),  # FLASK_ENV forgotten: wsgi.py falls back to development
])
@pytest.mark.parametrize('secret_key, jwt_secret_key', [
    (None, None), ('', ''), (None, SIGNING_VALUE),
    ('dev-secret-key-change-in-production', None),
    (FLASK_VALUE, 'ci-secret-key-minimum-32-characters'), (FLASK_VALUE, 'a' * 31),
])
def test_server_does_not_start(start, config_name, flask_env, secret_key, jwt_secret_key):
    with pytest.raises(SigningSecretError):
        start(config_name, flask_env, secret_key, jwt_secret_key)


@pytest.mark.parametrize('config_name', ['production', 'development', 'testing'])
def test_tokens_are_signed_with_jwt_secret_key(start, config_name):
    start(config_name, config_name, FLASK_VALUE, SIGNING_VALUE)
    assert jwt.decode(_signed_token(), SIGNING_VALUE, algorithms=['HS256'])['user_id'] == 7


def test_tokens_are_signed_with_secret_key_when_jwt_secret_key_is_unset(start):
    start('production', 'production', FLASK_VALUE, None)
    assert jwt.decode(_signed_token(), FLASK_VALUE, algorithms=['HS256'])['user_id'] == 7


def test_development_uses_a_new_random_value_and_says_so(start, caplog):
    first = start('development', 'development', None, None).config['JWT_SECRET_KEY']
    second = start('development', 'development', '', '').config['JWT_SECRET_KEY']
    assert first != second
    assert len(first) >= 32
    assert 'Sessions end when the application restarts' in caplog.text
    assert first not in caplog.text


@pytest.mark.parametrize('secret_key', ['dev-secret-key-change-in-production', 'change-me'])
def test_development_refuses_published_values_too(monkeypatch, secret_key):
    monkeypatch.setenv('FLASK_ENV', 'development')
    with pytest.raises(SigningSecretError):
        apply_signing_secrets({'SECRET_KEY': secret_key, 'JWT_SECRET_KEY': None})


@pytest.mark.parametrize('config', [ProductionConfig, DevelopmentConfig, TestingConfig])
def test_config_classes_take_the_environment_values(config):
    assert config.SECRET_KEY == FLASK_VALUE
    assert config.JWT_SECRET_KEY == SIGNING_VALUE


@pytest.mark.parametrize('path', [
    'deployment/docker-compose.microservices.yml',
    'deployment/layered/docker-compose.yml',
    'deployment/layered/docker-compose-ci-grpc.yml',
    'deployment/monolithic/docker-compose.yml',
])
def test_compose_files_require_both_secrets_for_every_application(path):
    services = yaml.safe_load((ROOT / path).read_text(encoding='utf-8'))['services']
    environments = [
        s['environment'] for s in services.values()
        if isinstance(s.get('environment'), dict) and 'FLASK_ENV' in s['environment']
    ]
    assert environments
    for environment in environments:
        for name in ('SECRET_KEY', 'JWT_SECRET_KEY'):
            assert re.fullmatch(r'\$\{(CI_)?%s:\?.+\}' % name, environment[name])


@pytest.mark.parametrize('path', ['k8s/controller-deployment.yaml', 'k8s/service-deployment.yaml',
                                  'k8s/repository-deployment.yaml'])
def test_kubernetes_deployments_pass_both_secrets(path):
    deployment = next(
        d for d in yaml.safe_load_all((ROOT / path).read_text(encoding='utf-8'))
        if d and d['kind'] == 'Deployment'
    )
    env = {e['name']: e for e in deployment['spec']['template']['spec']['containers'][0]['env']}
    for name in ('SECRET_KEY', 'JWT_SECRET_KEY'):
        assert env[name]['valueFrom']['secretKeyRef'] == {
            'name': 'arcana-cloud-secrets', 'key': name}


def test_example_environment_file_holds_no_secret():
    lines = (ROOT / '.env.example').read_text(encoding='utf-8').splitlines()
    assert {'SECRET_KEY=', 'JWT_SECRET_KEY=', 'INTERNAL_API_TOKEN='} <= set(lines)
