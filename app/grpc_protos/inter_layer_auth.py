"""
Inter-layer gRPC authentication.

Every call between layers (controller -> service -> repository) carries a shared
secret in the ``x-internal-auth`` metadata header. Servers reject calls without a
matching value with UNAUTHENTICATED. The secret comes only from the
``GRPC_SHARED_SECRET`` environment variable; there is deliberately no default, so a
layered gRPC process refuses to start when it is not configured.

Names (env var, metadata key, minimum length) match the other Arcana Cloud
implementations so layers written in different languages interoperate.
"""
import hashlib
import hmac
import os
from typing import Mapping, Optional

import grpc

INTER_LAYER_AUTH_HEADER = 'x-internal-auth'
SECRET_ENV_VAR = 'GRPC_SHARED_SECRET'
MIN_SECRET_LENGTH = 32


class InterLayerSecretError(RuntimeError):
    """Raised when GRPC_SHARED_SECRET is missing or too short."""


def load_inter_layer_secret(env: Optional[Mapping[str, str]] = None) -> str:
    """Read the shared secret; raise if it is unset or shorter than 32 characters."""
    source = os.environ if env is None else env
    secret = source.get(SECRET_ENV_VAR) or ''
    if len(secret) < MIN_SECRET_LENGTH:
        raise InterLayerSecretError(
            f'{SECRET_ENV_VAR} must be set to at least {MIN_SECRET_LENGTH} characters '
            'for layered gRPC deployments'
        )
    return secret


def is_valid_inter_layer_credential(presented, secret: str) -> bool:
    """Constant-time comparison (hashing first equalises lengths)."""
    if not isinstance(presented, str) or not presented:
        return False
    a = hashlib.sha256(presented.encode('utf-8')).digest()
    b = hashlib.sha256(secret.encode('utf-8')).digest()
    return hmac.compare_digest(a, b)


def _deny(request, context):
    context.abort(grpc.StatusCode.UNAUTHENTICATED, 'Unauthenticated')


class InterLayerAuthServerInterceptor(grpc.ServerInterceptor):
    """Rejects every call whose x-internal-auth metadata does not match the secret."""

    def __init__(self, secret: str):
        self._secret = secret
        self._deny_handler = grpc.unary_unary_rpc_method_handler(_deny)

    def intercept_service(self, continuation, handler_call_details):
        presented = None
        for key, value in handler_call_details.invocation_metadata or ():
            if key == INTER_LAYER_AUTH_HEADER:
                presented = value
                break
        if not is_valid_inter_layer_credential(presented, self._secret):
            return self._deny_handler
        return continuation(handler_call_details)


class _ClientCallDetails(grpc.ClientCallDetails):
    def __init__(self, details, metadata):
        self.method = details.method
        self.timeout = details.timeout
        self.metadata = metadata
        self.credentials = details.credentials
        self.wait_for_ready = getattr(details, 'wait_for_ready', None)
        self.compression = getattr(details, 'compression', None)


class InterLayerAuthClientInterceptor(grpc.UnaryUnaryClientInterceptor):
    """Attaches the shared secret to every outgoing unary call."""

    def __init__(self, secret: str):
        self._secret = secret

    def intercept_unary_unary(self, continuation, client_call_details, request):
        metadata = [
            (k, v) for k, v in (client_call_details.metadata or ())
            if k != INTER_LAYER_AUTH_HEADER
        ]
        metadata.append((INTER_LAYER_AUTH_HEADER, self._secret))
        return continuation(_ClientCallDetails(client_call_details, metadata), request)


def authenticated_channel(channel: grpc.Channel, secret: str) -> grpc.Channel:
    """Wrap a channel so every call carries the inter-layer credential."""
    return grpc.intercept_channel(channel, InterLayerAuthClientInterceptor(secret))
