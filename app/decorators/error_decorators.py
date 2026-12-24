"""
Error Decorators
Turn exceptions raised inside a view into the standard error response
"""
import logging
from functools import wraps
from typing import Callable

from app.utils.exceptions import APIException
from app.utils.response import error_response

logger = logging.getLogger(__name__)


def handle_api_errors(failure_message: str, failure_code: str) -> Callable:
    """
    Map exceptions from a view to error responses.

    Place it directly above the view function, under the auth and validation decorators.

    Args:
        failure_message: Message for an unexpected failure (500)
        failure_code: Error code for an unexpected failure (500)

    Usage:
        @auth_bp.route('/login', methods=['POST'])
        @validate_schema(LoginSchema)
        @handle_api_errors('Login failed', 'LOGIN_FAILED')
        def login():
            ...

    An APIException keeps its own status, code and details. Anything else becomes a 500
    whose cause is written to the log only: exception text can hold SQL, paths or hosts.
    """
    def decorator(f: Callable) -> Callable:
        @wraps(f)
        def decorated_function(*args, **kwargs):
            try:
                return f(*args, **kwargs)
            except APIException as e:
                return error_response(
                    message=e.message,
                    status_code=e.status_code,
                    error_code=e.error_code,
                    details=e.details
                )
            except Exception:
                logger.exception('%s: %s', failure_code, failure_message)
                return error_response(
                    message=failure_message,
                    status_code=500,
                    error_code=failure_code
                )

        return decorated_function

    return decorator
