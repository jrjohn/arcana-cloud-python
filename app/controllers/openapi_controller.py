"""
OpenAPI Controller
Serves the generated OpenAPI 3 document (JSON only, no interactive UI) without authentication.
"""
from flask import Blueprint, current_app, jsonify

from app.extensions import limiter
from app.openapi import build_openapi_spec

openapi_bp = Blueprint('openapi', __name__, url_prefix='/api-docs')


@openapi_bp.route('/openapi.json', methods=['GET'])
@limiter.exempt
def openapi_document():
    """OpenAPI 3 document of the public REST API"""
    spec = current_app.extensions.get('openapi_spec')
    if spec is None:
        spec = build_openapi_spec(current_app)
        current_app.extensions['openapi_spec'] = spec
    return jsonify(spec), 200
