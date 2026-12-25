"""
Service-to-service authentication for internal layer endpoints.

Internal endpoints (``/internal/*`` on the service layer, ``/repository/*`` on the
repository layer) are only registered in layered HTTP deployments.  Every request to
them must carry the shared secret from ``INTERNAL_API_TOKEN`` in the
``X-Internal-Token`` header.  There is deliberately no default value: a layer that
serves internal endpoints refuses to start when the secret is missing or too short.
"""
import hmac
import os
from typing import Dict, Iterable, Optional

from flask import Blueprint, current_app, request

from app.utils.response import error_response
from app.utils.signing_secrets import SigningSecretError, check_secret

INTERNAL_TOKEN_ENV = 'INTERNAL_API_TOKEN'
INTERNAL_TOKEN_HEADER = 'X-Internal-Token'
MIN_TOKEN_LENGTH = 32
_CONFIG_KEY = 'INTERNAL_API_TOKEN'


class InternalAuthConfigError(RuntimeError):
    """Raised at startup when internal endpoints would be served without a usable secret."""


def load_internal_token() -> Optional[str]:
    """Return the configured shared secret, or None when unset."""
    value = os.getenv(INTERNAL_TOKEN_ENV, '').strip()
    return value or None


def require_internal_token() -> str:
    """Return the shared secret or fail fast; used before registering internal endpoints."""
    token = load_internal_token()
    if token is None:
        raise InternalAuthConfigError(
            f'{INTERNAL_TOKEN_ENV} must be set to serve internal layer endpoints'
        )
    if len(token) < MIN_TOKEN_LENGTH:
        raise InternalAuthConfigError(
            f'{INTERNAL_TOKEN_ENV} must be at least {MIN_TOKEN_LENGTH} characters'
        )
    try:
        return check_secret(INTERNAL_TOKEN_ENV, token)
    except SigningSecretError as exc:
        raise InternalAuthConfigError(str(exc)) from exc


def _token_matches(expected: Optional[str]) -> bool:
    supplied = request.headers.get(INTERNAL_TOKEN_HEADER, '')
    if not expected or not supplied:
        return False
    return hmac.compare_digest(supplied.encode(), expected.encode())


def is_authenticated_internal_request() -> bool:
    """True when the current request carries the valid internal secret."""
    return _token_matches(current_app.config.get(_CONFIG_KEY))


def protect_internal_blueprints(app, blueprints: Iterable[Blueprint], token: str) -> None:
    """Reject any request to the given blueprints that lacks the valid internal secret."""
    app.config[_CONFIG_KEY] = token
    protected = frozenset(bp.name for bp in blueprints)

    @app.before_request
    def _check_internal_token():
        if request.blueprint not in protected:
            return None
        if not request.headers.get(INTERNAL_TOKEN_HEADER):
            return error_response('Internal authentication required', 401, 'UNAUTHORIZED')
        if not is_authenticated_internal_request():
            return error_response('Invalid internal credentials', 403, 'FORBIDDEN')
        return None


def internal_auth_headers() -> Dict[str, str]:
    """Headers a layer client attaches when calling another layer's internal endpoints."""
    token = load_internal_token()
    return {INTERNAL_TOKEN_HEADER: token} if token else {}
