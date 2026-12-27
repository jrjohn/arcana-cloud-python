"""
Pytest Configuration and Fixtures
pytest configuration and test fixtures
"""
import os
from types import SimpleNamespace

# Test-only values; set before the import below, which reads the environment
os.environ.setdefault('SECRET_KEY', 'unit-test-flask-value-0123456789abc')
os.environ.setdefault('JWT_SECRET_KEY', 'unit-test-signing-value-0123456789')

import pytest
from flask import Flask
from app import create_app, di_container
from app.extensions import db as _db
from app.models.user import User, UserRole

# Test constants (SonarQube S1192 - avoid string literal duplication)
LOGIN_ENDPOINT = "/api/v1/auth/login"
REGISTER_ENDPOINT = "/api/v1/auth/register"
AUTH_ME_ENDPOINT = "/api/v1/auth/me"
TEST_USER_EMAIL = "test@example.com"
ADMIN_USER_EMAIL = "admin@example.com"
CONTENT_TYPE_JSON = "application/json"


def pytest_sessionfinish(session, exitstatus):
    """With FAIL_ON_SKIP=1 (the CI test lane sets it) a skipped test fails the run."""
    if os.getenv('FAIL_ON_SKIP') != '1' or exitstatus != pytest.ExitCode.OK:
        return
    reporter = session.config.pluginmanager.get_plugin('terminalreporter')
    skipped = reporter.stats.get('skipped', [])
    if skipped:
        for report in skipped:
            reporter.write_line(f'SKIPPED IN CI: {report.nodeid}', red=True)
        session.exitstatus = pytest.ExitCode.TESTS_FAILED


@pytest.fixture(scope='session')
def app() -> Flask:
    """Create test application, with a service container of its own (see client)"""
    others = di_container._container
    di_container._container = None
    app = create_app('testing')
    app.extensions['test_container'], di_container._container = di_container._container, others
    return app


@pytest.fixture(scope='function')
def client(app, monkeypatch):
    """Create test client"""
    # The container is process-wide, and unit tests put replaced services into it
    monkeypatch.setattr(di_container, '_container', app.extensions['test_container'])
    deployment_mode = os.getenv('DEPLOYMENT_MODE', 'monolithic')

    if deployment_mode == 'microservices':
        # Use HTTP client for microservices mode (makes actual HTTP requests)
        from tests.http_client import HTTPTestClient
        return HTTPTestClient()

    # Use Flask test client for monolithic/layered modes
    return app.test_client()


@pytest.fixture(scope='session')
def db_session(app):
    """Create database session for the entire test session"""
    with app.app_context():
        _db.create_all()
        yield _db
        _db.session.remove()


@pytest.fixture(scope='function')
def db(app, db_session):
    """Create test database per function"""
    deployment_mode = os.getenv('DEPLOYMENT_MODE', 'monolithic')

    with app.app_context():
        yield db_session

        # Clean up test-created users after each test
        # Keep fixture users (testuser, admin) but delete all others
        try:
            if deployment_mode == 'monolithic':
                # Direct database cleanup for monolithic mode
                users_to_delete = db_session.session.query(User).filter(
                    ~User.username.in_(['testuser', 'admin'])
                ).all()

                for user in users_to_delete:
                    db_session.session.delete(user)

                db_session.session.commit()
            # For microservices/layered mode, cleanup happens between test runs
            # via the benchmark script, not per-test (to avoid API overhead)
        except Exception:
            db_session.session.rollback()

        # In layered/microservices mode, don't drop tables
        # The database is shared with external service processes
        # Only clean data in monolithic mode
        if deployment_mode == 'monolithic':
            db_session.session.rollback()


@pytest.fixture(scope='function')
def sample_user(app, db, client) -> User:
    """Create sample user (function-scoped to ensure availability for each test)"""
    import logging
    from app.models.user import UserStatus
    deployment_mode = os.getenv('DEPLOYMENT_MODE', 'monolithic')

    if deployment_mode == 'microservices':
        # In microservices mode, try to log in first
        # If login fails, recreate the user via registration endpoint
        logging.info("[FIXTURE] sample_user: Attempting login in microservices mode")
        login_response = client.post(LOGIN_ENDPOINT, json={
            'username_or_email': 'testuser',
            'password': 'TestPass123'
        })

        logging.info(f"[FIXTURE] Login response status: {login_response.status_code}")

        # If login fails, recreate the user via registration
        if login_response.status_code != 200:
            logging.warning(f"[FIXTURE] Login failed, attempting to recreate user via registration")
            register_response = client.post(REGISTER_ENDPOINT, json={
                'username': 'testuser',
                'email': TEST_USER_EMAIL,
                'password': 'TestPass123',
                'first_name': 'Test',
                'last_name': 'User'
            })
            logging.info(f"[FIXTURE] Registration response status: {register_response.status_code}")

            if register_response.status_code == 201:
                logging.info("[FIXTURE] User recreated successfully, attempting login again")
                login_response = client.post(LOGIN_ENDPOINT, json={
                    'username_or_email': 'testuser',
                    'password': 'TestPass123'
                })
                logging.info(f"[FIXTURE] Second login response status: {login_response.status_code}")
            else:
                logging.error(f"[FIXTURE] Registration failed: {register_response.json}")

        if login_response.status_code == 200:
            logging.info(f"[FIXTURE] Login response data: {login_response.json}")
            access_token = login_response.json['data']['access_token']
            logging.info(f"[FIXTURE] Access token obtained: {access_token[:50]}...")

            # Get current user to fetch the ID
            logging.info("[FIXTURE] Fetching current user via /api/v1/auth/me")
            me_response = client.get(AUTH_ME_ENDPOINT, headers={
                'Authorization': f'Bearer {access_token}'
            })

            logging.info(f"[FIXTURE] /auth/me response status: {me_response.status_code}")
            logging.info(f"[FIXTURE] /auth/me response data: {me_response.json}")

            if me_response.status_code == 200:
                user_data = me_response.json['data']
                user_id = user_data['id']
                logging.info(f"[FIXTURE] Successfully got user ID: {user_id}")

                # Create a mock user object with the actual ID
                class MockUser:
                    def __init__(self, user_id):
                        self.id = user_id
                        self.username = 'testuser'
                        self.email = TEST_USER_EMAIL
                        self.password = 'TestPass123'
                        self.role = UserRole.USER
                        self.first_name = 'Test'
                        self.last_name = 'User'

                return MockUser(user_id)
            else:
                logging.error(f"[FIXTURE] /auth/me failed with status {me_response.status_code}")
        else:
            logging.error(f"[FIXTURE] All attempts to get user failed")

        # Fallback: create mock user without ID
        logging.warning("[FIXTURE] Falling back to MockUser with id=None")
        class MockUser:
            def __init__(self):
                self.id = None
                self.username = 'testuser'
                self.email = TEST_USER_EMAIL
                self.password = 'TestPass123'
                self.role = UserRole.USER
                self.first_name = 'Test'
                self.last_name = 'User'

        return MockUser()

    # Monolithic/layered mode: use direct database access
    with app.app_context():
        # Always check if user exists first
        existing_user = db.session.query(User).filter_by(username='testuser').first()
        if existing_user:
            # Reset user to active status and correct password in case previous test modified it
            existing_user.setPassword('TestPass123')  # Use setPassword() method to properly hash
            existing_user.status = UserStatus.ACTIVE  # Ensure active
            existing_user.is_active = True
            existing_user.first_name = 'Test'
            existing_user.last_name = 'User'
            db.session.commit()
            db.session.refresh(existing_user)
            return existing_user

        # Create new user if doesn't exist
        user = User(
            username='testuser',
            email=TEST_USER_EMAIL,
            password='TestPass123',
            role=UserRole.USER,
            first_name='Test',
            last_name='User'
        )

        db.session.add(user)
        db.session.commit()
        db.session.refresh(user)
        return user


@pytest.fixture(scope='function')
def admin_user(app, db, client) -> User:
    """Create admin user (function-scoped to ensure availability for each test)"""
    from app.models.user import UserStatus
    deployment_mode = os.getenv('DEPLOYMENT_MODE', 'monolithic')

    if deployment_mode == 'microservices':
        # In microservices mode, admin user already exists from fixture population
        # Get user ID by logging in and fetching current user info
        login_response = client.post(LOGIN_ENDPOINT, json={
            'username_or_email': 'admin',
            'password': 'AdminPass123'
        })

        if login_response.status_code == 200:
            access_token = login_response.json['data']['access_token']

            # Get current user to fetch the ID
            me_response = client.get(AUTH_ME_ENDPOINT, headers={
                'Authorization': f'Bearer {access_token}'
            })

            if me_response.status_code == 200:
                user_data = me_response.json['data']

                # Create a mock user object with the actual ID
                class MockUser:
                    def __init__(self, user_id):
                        self.id = user_id
                        self.username = 'admin'
                        self.email = ADMIN_USER_EMAIL
                        self.password = 'AdminPass123'
                        self.role = UserRole.ADMIN
                        self.first_name = 'Admin'
                        self.last_name = 'User'

                return MockUser(user_data['id'])

        # Fallback: create mock user without ID
        class MockUser:
            def __init__(self):
                self.id = None
                self.username = 'admin'
                self.email = ADMIN_USER_EMAIL
                self.password = 'AdminPass123'
                self.role = UserRole.ADMIN
                self.first_name = 'Admin'
                self.last_name = 'User'

        return MockUser()

    # Monolithic/layered mode: use direct database access
    with app.app_context():
        # Always check if user exists first
        existing_user = db.session.query(User).filter_by(username='admin').first()
        if existing_user:
            # Reset user to active status and correct password in case previous test modified it
            existing_user.setPassword('AdminPass123')  # Use setPassword() method to properly hash
            existing_user.status = UserStatus.ACTIVE  # Ensure active
            existing_user.is_active = True
            existing_user.first_name = 'Admin'
            existing_user.last_name = 'User'
            db.session.commit()
            db.session.refresh(existing_user)
            return existing_user

        # Create new user if doesn't exist
        user = User(
            username='admin',
            email=ADMIN_USER_EMAIL,
            password='AdminPass123',
            role=UserRole.ADMIN,
            first_name='Admin',
            last_name='User'
        )

        db.session.add(user)
        db.session.commit()
        db.session.refresh(user)
        return user


def _login(client, username: str, password: str) -> dict:
    """Log in through the API, as a client does; the tokens from the answer"""
    response = client.post(LOGIN_ENDPOINT, json={'username_or_email': username, 'password': password})
    assert response.status_code == 200, response.json
    return response.json['data']


@pytest.fixture(scope='function')
def sample_token(sample_user, client) -> SimpleNamespace:
    """The access and refresh token of the sample user"""
    return SimpleNamespace(**_login(client, 'testuser', 'TestPass123'))


@pytest.fixture(scope='function')
def auth_headers(sample_token) -> dict:
    """Authentication headers of the sample user"""
    return {'Authorization': f'Bearer {sample_token.access_token}', 'Content-Type': CONTENT_TYPE_JSON}


@pytest.fixture(scope='function')
def admin_auth_headers(admin_user, client) -> dict:
    """Authentication headers of the administrator"""
    token = _login(client, 'admin', 'AdminPass123')['access_token']
    return {'Authorization': f'Bearer {token}', 'Content-Type': CONTENT_TYPE_JSON}
