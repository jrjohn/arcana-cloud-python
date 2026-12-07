"""OpenAPI document generation (built from the registered Flask routes)."""
from app.openapi.spec_builder import build_openapi_spec

__all__ = ['build_openapi_spec']
