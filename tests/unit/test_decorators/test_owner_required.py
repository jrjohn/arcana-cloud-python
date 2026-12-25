"""owner_required: who may act on /users/<user_id>."""
from types import SimpleNamespace

import pytest
from flask import Flask, g

from app.decorators.auth_decorators import owner_required
from app.models.user import UserRole


@pytest.mark.parametrize('allow_admin,role,user_id,status', [
    (False, UserRole.USER, 7, 200),
    (False, UserRole.USER, 8, 403),
    (False, UserRole.ADMIN, 8, 403),
    (True, UserRole.USER, 8, 403),
    (True, UserRole.ADMIN, 8, 200),
])
def test_owner_required(allow_admin, role, user_id, status):
    app = Flask(__name__)

    @app.before_request
    def login():
        g.current_user = SimpleNamespace(id=7, role=role)

    @app.route('/users/<int:user_id>')
    @owner_required(allow_admin=allow_admin)
    def view(user_id):
        return {'user_id': user_id}

    res = app.test_client().get(f'/users/{user_id}')
    assert res.status_code == status
    if status == 403:
        assert res.get_json()['error']['code'] == 'PERMISSION_DENIED'
