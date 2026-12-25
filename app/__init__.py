"""
Flask Application Factory
Create Flask application using Factory Pattern
"""
from flask import Flask
from flask_cors import CORS

from app.config import get_config
from app.extensions import db, migrate, ma, limiter
from app.container import Container
from app.utils.signing_secrets import apply_signing_secrets


def create_app(config_name: str = 'development') -> Flask:
    """
    Application factory function

    Args:
        config_name: Configuration name ('development', 'testing', 'production')

    Returns:
        Flask application instance
    """
    app = Flask(__name__)

    # Load configuration
    config = get_config(config_name)
    app.config.from_object(config)
    apply_signing_secrets(app.config)

    # Initialize extensions
    initialize_extensions(app)

    # Setup CORS
    # Allowed origins come from CORS_ORIGINS (comma-separated; default "*")
    CORS(app, resources={r"/api/*": {"origins": app.config.get('CORS_ORIGINS', ['*'])}})

    # Initialize dependency injection container (legacy - for backward compatibility)
    container = Container()
    container.config.from_dict(app.config)
    app.container = container

    # Initialize new DI container for communication layer
    with app.app_context():
        from app.di_container import initialize_dependencies
        initialize_dependencies(app)

    # Register blueprints
    register_blueprints(app)

    # Register error handlers
    register_error_handlers(app)

    # Health check endpoints (must be after limiter initialization)
    register_health_checks(app)

    return app


def initialize_extensions(app: Flask) -> None:
    """Initialize Flask extensions"""
    db.init_app(app)
    migrate.init_app(app, db)
    ma.init_app(app)

    # Only initialize rate limiter if enabled
    if app.config.get('RATELIMIT_ENABLED', True):
        limiter.init_app(app)
    else:
        # Disable limiter for tests
        limiter._enabled = False


def register_blueprints(app: Flask) -> None:
    """Register blueprints based on deployment layer"""
    import os
    deployment_layer = os.getenv('DEPLOYMENT_LAYER', 'monolithic')

    # Controller layer: Register external API controllers
    if deployment_layer in ['monolithic', 'controller']:
        from app.controllers import auth_bp, user_bp

        app.register_blueprint(auth_bp, url_prefix='/api/v1/auth')
        app.register_blueprint(user_bp, url_prefix='/api/v1/users')

        from app.controllers.openapi_controller import openapi_bp
        app.register_blueprint(openapi_bp)  # GET /api-docs/openapi.json (no auth)

    # Internal layer endpoints exist only for layered HTTP deployments.  Monolithic
    # mode calls services in-process and must not expose them; gRPC mode serves the
    # layers over gRPC, so the Flask routes would never be reached there either.
    if os.getenv('COMMUNICATION_PROTOCOL', 'http').lower() == 'grpc':
        return

    if deployment_layer == 'service':
        from app.services.routes import user_service_bp, auth_service_bp
        _register_internal_blueprints(app, [user_service_bp, auth_service_bp])

    if deployment_layer == 'repository':
        from app.repositories.routes import user_repository_bp
        _register_internal_blueprints(app, [user_repository_bp])


def _register_internal_blueprints(app: Flask, blueprints) -> None:
    """Register layer-to-layer endpoints behind the shared internal secret.

    Fails fast (no default secret) when INTERNAL_API_TOKEN is missing.  The endpoints
    are not exempt from rate limiting; only requests that already carry the valid
    secret skip the limiter.
    """
    from app.decorators.internal_auth_decorators import (
        is_authenticated_internal_request,
        protect_internal_blueprints,
        require_internal_token,
    )

    token = require_internal_token()
    for blueprint in blueprints:
        app.register_blueprint(blueprint)
    protect_internal_blueprints(app, blueprints, token)

    if is_authenticated_internal_request not in limiter._request_filters:
        limiter.request_filter(is_authenticated_internal_request)


def register_error_handlers(app: Flask) -> None:
    """Register global error handlers"""
    from app.utils.exceptions import APIException
    from app.utils.response import error_response

    @app.errorhandler(APIException)
    def handle_api_exception(error):
        return error_response(error.message, error.status_code, error.error_code)

    @app.errorhandler(404)
    def handle_not_found(error):
        return error_response('Resource not found', 404, 'NOT_FOUND')

    @app.errorhandler(500)
    def handle_internal_error(error):
        return error_response('Internal server error', 500, 'INTERNAL_ERROR')


def register_health_checks(app: Flask) -> None:
    """Register health check endpoints"""
    from flask import jsonify

    @app.route('/health')
    @limiter.exempt  # Exempt health checks from rate limiting
    def health():
        """Liveness check"""
        return jsonify({'status': 'healthy'}), 200

    @app.route('/ready')
    @limiter.exempt  # Exempt readiness checks from rate limiting
    def ready():
        """Readiness check"""
        try:
            # Check database connection
            from sqlalchemy import text
            db.session.execute(text('SELECT 1'))
            return jsonify({'status': 'ready'}), 200
        except Exception as e:
            return jsonify({'status': 'not ready', 'error': str(e)}), 503
