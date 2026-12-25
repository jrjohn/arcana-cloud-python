"""
Start-up check of the secrets that sign tokens.

There is deliberately no default value: a missing, short or example secret stops the
application. Error and log messages never contain the value.
"""
import logging
import os
import secrets
from typing import MutableMapping, Optional

MIN_SECRET_LENGTH = 32
_HINT = '(generate one with: openssl rand -hex 32)'

# Environments that may start without a secret. FLASK_ENV must say so explicitly:
# an unset or unknown value is treated like production.
_LOCAL_ENVIRONMENTS = frozenset({'development', 'testing'})

# Parts of the example values that this repository has published
_EXAMPLE_MARKERS = (
    '${', 'change-me', 'changeme', 'change-this', 'change-in-production',
    'secret-key', 'jwt-secret', 'replace-with',
)

logger = logging.getLogger(__name__)


class SigningSecretError(RuntimeError):
    """Raised at start-up when a secret must not be used."""


def check_secret(name: str, value: Optional[str]) -> str:
    """Return the value, or raise if it is missing, an example value or too short."""
    if not value or not value.strip():
        raise SigningSecretError(f'{name} is required {_HINT}')
    lowered = value.lower()
    if any(marker in lowered for marker in _EXAMPLE_MARKERS):
        raise SigningSecretError(f'{name} is an example value: set a random one {_HINT}')
    if len(value) < MIN_SECRET_LENGTH:
        raise SigningSecretError(
            f'{name} is too short: use at least {MIN_SECRET_LENGTH} characters {_HINT}'
        )
    return value


def _is_local_environment() -> bool:
    return os.getenv('FLASK_ENV', '').lower() in _LOCAL_ENVIRONMENTS


def _resolve(name: str, value: Optional[str]) -> str:
    if not value and _is_local_environment():
        logger.warning(
            '%s is not set: using a random value for this process. '
            'Sessions end when the application restarts.', name
        )
        return secrets.token_hex(MIN_SECRET_LENGTH)
    return check_secret(name, value)


def apply_signing_secrets(config: MutableMapping) -> None:
    """Check SECRET_KEY and JWT_SECRET_KEY; tokens are signed with SECRET_KEY if the latter is unset."""
    config['SECRET_KEY'] = _resolve('SECRET_KEY', config.get('SECRET_KEY'))
    config['JWT_SECRET_KEY'] = check_secret(
        'JWT_SECRET_KEY', config.get('JWT_SECRET_KEY') or config['SECRET_KEY']
    )
