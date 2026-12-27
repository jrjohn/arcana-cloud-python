"""
Security wiring through the real application factory (create_app).

These tests exercise the code path production uses: create_app() reads the
config class, wires Flask-CORS and Flask-Limiter, and registers blueprints.
"""
import pytest
from limits.storage import RedisStorage

import app.config as app_config
from app import create_app
from app.extensions import limiter


def _make_config(**overrides):
    return type('WiringTestConfig', (app_config.TestingConfig,), overrides)


@pytest.fixture
def app_with(monkeypatch):
    def build(**overrides):
        monkeypatch.setitem(app_config.config_map, 'wiring-test', _make_config(**overrides))
        return create_app('wiring-test')
    yield build
    # limiter is a process-wide singleton: leave it in memory and disabled for the rest of the suite
    build(RATELIMIT_ENABLED=True, RATELIMIT_STORAGE_URI='memory://')
    limiter.reset()
    limiter._enabled = False


def test_cors_allows_only_configured_origins(app_with):
    application = app_with(CORS_ORIGINS=['https://allowed.example'])
    client = application.test_client()

    allowed = client.options('/api/v1/auth/login', headers={
        'Origin': 'https://allowed.example', 'Access-Control-Request-Method': 'POST'})
    denied = client.options('/api/v1/auth/login', headers={
        'Origin': 'https://evil.example', 'Access-Control-Request-Method': 'POST'})

    assert allowed.headers.get('Access-Control-Allow-Origin') == 'https://allowed.example'
    assert 'Access-Control-Allow-Origin' not in denied.headers



@pytest.mark.parametrize('origins', [['*'], ['https://allowed.example']])
def test_cors_never_allows_credentials(app_with, origins):
    client = app_with(CORS_ORIGINS=origins).test_client()
    for method in ('OPTIONS', 'POST'):
        response = client.open('/api/v1/auth/login', method=method, json={}, headers={
            'Origin': 'https://allowed.example', 'Access-Control-Request-Method': 'POST'})
        # the application answers by itself: nginx passes preflights through
        assert response.headers.get('Access-Control-Allow-Origin') in ('*', 'https://allowed.example')
        assert 'Access-Control-Allow-Credentials' not in response.headers


def test_rate_limiter_returns_429_when_enabled(app_with):
    application = app_with(RATELIMIT_ENABLED=True, RATELIMIT_STORAGE_URI='memory://')
    client = application.test_client()
    limiter.reset()

    statuses = [client.post('/api/v1/auth/login', json={}).status_code for _ in range(60)]

    assert 429 in statuses
    # /health is exempt so probes keep working under load
    assert client.get('/health').status_code == 200


def test_rate_limits_are_counted_in_redis_by_default(app_with):
    app_with(RATELIMIT_ENABLED=True)

    assert app_config.Config.RATELIMIT_STORAGE_URI == app_config.Config.REDIS_URL
    assert isinstance(limiter.storage, RedisStorage)


def test_rate_limiter_still_limits_when_redis_is_down(app_with):
    application = app_with(RATELIMIT_ENABLED=True, RATELIMIT_STORAGE_URI='redis://127.0.0.1:1/0')
    client = application.test_client()

    statuses = [client.post('/api/v1/auth/login', json={}).status_code for _ in range(60)]

    assert 429 in statuses
    assert 500 not in statuses
