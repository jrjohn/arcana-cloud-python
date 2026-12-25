"""
Auth Controller
Authentication API controller
"""
from flask import request, g

from app.controllers import auth_bp
from app.decorators.auth_decorators import token_required
from app.decorators.error_decorators import handle_api_errors
from app.decorators.validation_decorators import validate_schema
from app.mappers.token_mapper import to_token_list
from app.schemas.auth_schema import LoginSchema, RegisterSchema, RefreshTokenSchema
from app.utils.response import success_response

# Import DI container
from app.di_container import get_auth_service


@auth_bp.route('/register', methods=['POST'])
@validate_schema(RegisterSchema)
@handle_api_errors('Registration failed', 'REGISTRATION_FAILED')
def register():
    """User registration"""
    data = request.validated_data
    result = get_auth_service().register(
        username=data['username'],
        email=data['email'],
        password=data['password'],
        first_name=data.get('first_name'),
        last_name=data.get('last_name')
    )
    return success_response(data=result, message='User registered successfully', status_code=201)


@auth_bp.route('/login', methods=['POST'])
@validate_schema(LoginSchema)
@handle_api_errors('Login failed', 'LOGIN_FAILED')
def login():
    """User login"""
    data = request.validated_data
    client_name = request.headers.get('User-Agent', 'Unknown')
    result = get_auth_service().login(
        username_or_email=data['username_or_email'],
        password=data['password'],
        client_name=client_name,
        ip_address=request.remote_addr,
        user_agent=client_name
    )
    return success_response(data=result, message='Login successful')


@auth_bp.route('/logout', methods=['POST'])
@token_required
@handle_api_errors('Logout failed', 'LOGOUT_FAILED')
def logout():
    """User logout"""
    token = request.headers.get('Authorization', '').split(' ')[-1]
    get_auth_service().logout(token)
    return success_response(message='Logout successful')


@auth_bp.route('/refresh', methods=['POST'])
@validate_schema(RefreshTokenSchema)
@handle_api_errors('Token refresh failed', 'REFRESH_FAILED')
def refresh_token():
    """刷新 Token"""
    result = get_auth_service().refreshToken(request.validated_data['refresh_token'])
    return success_response(data=result, message='Token refreshed successfully')


@auth_bp.route('/me', methods=['GET'])
@token_required
@handle_api_errors('Failed to get user info', 'GET_USER_FAILED')
def get_current_user():
    """Get current user information"""
    return success_response(data=g.current_user.toDict(), message='User info retrieved successfully')


@auth_bp.route('/tokens', methods=['GET'])
@token_required
@handle_api_errors('Failed to get tokens', 'GET_TOKENS_FAILED')
def get_user_tokens():
    """Get all valid tokens for current user"""
    tokens = get_auth_service().getUserTokens(g.current_user.id)
    return success_response(
        data={'tokens': to_token_list(tokens)},
        message='Tokens retrieved successfully'
    )


@auth_bp.route('/tokens/revoke-all', methods=['POST'])
@token_required
@handle_api_errors('Failed to revoke tokens', 'REVOKE_TOKENS_FAILED')
def revoke_all_tokens():
    """Revoke all tokens for current user"""
    count = get_auth_service().revokeAllTokens(g.current_user.id)
    return success_response(
        data={'revoked_count': count},
        message=f'Successfully revoked {count} tokens'
    )
