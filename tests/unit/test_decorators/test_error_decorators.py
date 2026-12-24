"""handle_api_errors: status, code and details for each kind of failure, and what is hidden."""
import logging

import pytest
from flask import Flask

from app.decorators.error_decorators import handle_api_errors
from app.utils.exceptions import NotFoundError


@pytest.fixture
def client():
    app = Flask(__name__)

    @app.route('/ok')
    @handle_api_errors('Lookup failed', 'LOOKUP_FAILED')
    def ok():
        return {'value': 1}

    @app.route('/missing')
    @handle_api_errors('Lookup failed', 'LOOKUP_FAILED')
    def missing():
        raise NotFoundError('No such user', resource_type='user')

    @app.route('/broken')
    @handle_api_errors('Lookup failed', 'LOOKUP_FAILED')
    def broken():
        raise RuntimeError('SELECT secret FROM users at db.internal')

    return app.test_client()


def test_result_passes_through(client):
    assert client.get('/ok').get_json() == {'value': 1}


def test_api_exception_keeps_its_own_status_code_and_details(client):
    res = client.get('/missing')
    assert res.status_code == 404
    assert res.get_json()['error'] == {
        'code': 'NOT_FOUND', 'message': 'No such user', 'details': {'resource_type': 'user'}
    }


def test_unexpected_error_is_logged_but_not_sent_to_the_client(client, caplog):
    with caplog.at_level(logging.ERROR):
        res = client.get('/broken')
    assert res.status_code == 500
    assert res.get_json()['error'] == {
        'code': 'LOOKUP_FAILED', 'message': 'Lookup failed', 'details': {}
    }
    assert 'db.internal' not in res.get_data(as_text=True)
    assert 'db.internal' in caplog.text
