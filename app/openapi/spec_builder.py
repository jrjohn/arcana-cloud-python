"""
OpenAPI 3 document built from the routes Flask actually registered.

Paths and methods come from ``app.url_map``; request bodies come from the Marshmallow schema
that ``@validate_schema`` / ``@document_request_body`` attached to the view; bearer auth comes
from ``@token_required``. Nothing is listed by hand, so a new route shows up automatically.
"""
import re
from typing import Iterable

from apispec import APISpec
from apispec.ext.marshmallow import MarshmallowPlugin
from flask import Flask

# Blueprints that make up the public REST surface of the controller layer.
DOCUMENTED_BLUEPRINTS = ('auth', 'user', 'public_users')
_PARAM = re.compile(r'<(?:(?P<conv>[a-z]+):)?(?P<name>\w+)>')
_IGNORED_METHODS = {'HEAD', 'OPTIONS'}


def _openapi_path(rule: str) -> tuple[str, list[dict]]:
    params = []
    for m in _PARAM.finditer(rule):
        kind = 'integer' if m.group('conv') == 'int' else 'string'
        params.append({'name': m.group('name'), 'in': 'path', 'required': True,
                       'schema': {'type': kind}})
    return _PARAM.sub(lambda m: '{' + m.group('name') + '}', rule), params


def _operation(view, endpoint: str, params: list[dict]) -> dict:
    tag = endpoint.split('.', 1)[0]
    summary = (view.__doc__ or '').strip().splitlines()
    op: dict = {
        'tags': [tag],
        'operationId': endpoint.replace('.', '_'),
        'summary': summary[0].strip() if summary else endpoint,
        'responses': {'200': {'description': 'Success'}, '400': {'description': 'Bad request'}},
    }
    if params:
        op['parameters'] = params
    schema = getattr(view, 'openapi_request_schema', None)
    if schema is not None:
        location = getattr(view, 'openapi_request_location', 'json')
        if location == 'json':
            op['requestBody'] = {'required': True,
                                 'content': {'application/json': {'schema': schema}}}
        else:
            op.setdefault('parameters', []).append({'in': 'query', 'schema': schema})
    if getattr(view, 'openapi_requires_auth', False):
        op['security'] = [{'bearerAuth': []}]
        op['responses']['401'] = {'description': 'Missing or invalid bearer token'}
        op['responses']['403'] = {'description': 'Not allowed'}
    return op


def _documented_rules(app: Flask) -> Iterable:
    for rule in sorted(app.url_map.iter_rules(), key=lambda r: r.rule):
        if rule.endpoint.split('.', 1)[0] in DOCUMENTED_BLUEPRINTS:
            yield rule


def build_openapi_spec(app: Flask) -> dict:
    """Return the OpenAPI 3.0 document (a plain dict) for ``app``'s public REST routes."""
    spec = APISpec(
        title='Arcana Cloud Python API',
        version=app.config.get('API_VERSION', '1.0.0'),
        openapi_version='3.0.3',
        plugins=[MarshmallowPlugin()],
    )
    spec.components.security_scheme(
        'bearerAuth', {'type': 'http', 'scheme': 'bearer', 'bearerFormat': 'JWT'})
    paths: dict[str, dict] = {}
    for rule in _documented_rules(app):
        path, params = _openapi_path(rule.rule)
        view = app.view_functions[rule.endpoint]
        for method in sorted((rule.methods or set()) - _IGNORED_METHODS):
            paths.setdefault(path, {})[method.lower()] = _operation(view, rule.endpoint, params)
    for path, operations in paths.items():
        spec.path(path=path, operations=operations)
    return spec.to_dict()
