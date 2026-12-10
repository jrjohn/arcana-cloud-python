"""
Flask Application Factory
Create Flask application using Factory Pattern
"""
from flask import Flask
from flask_cors import CORS

from app.config import get_config
from app.extensions import db, migrate, ma, limiter
from app.container import Container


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

    # Service layer: Register internal service API endpoints
    if deployment_layer in ['monolithic', 'service']:
        from app.services.routes import user_service_bp, auth_service_bp

        app.register_blueprint(user_service_bp)  # Internal API at /internal/users
        app.register_blueprint(auth_service_bp)  # Internal API at /internal/auth

        # Exempt internal service blueprints from rate limiting
        limiter.exempt(user_service_bp)
        limiter.exempt(auth_service_bp)

    # Repository layer: Register repository HTTP endpoints for microservices mode
    if deployment_layer == 'repository':
        from app.repositories.routes import user_repository_bp

        app.register_blueprint(user_repository_bp)  # Repository API at /repository/users

        # Exempt repository blueprint from rate limiting
        limiter.exempt(user_repository_bp)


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
