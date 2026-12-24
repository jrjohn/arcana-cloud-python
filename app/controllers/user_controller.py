"""
User Controller
User management API controller with abstract communication layer
"""
from flask import request

from app.controllers import user_bp
from app.decorators.auth_decorators import owner_required, token_required, role_required
from app.decorators.error_decorators import handle_api_errors
from app.decorators.validation_decorators import (
    validate_schema,
    validate_pagination,
    document_request_body
)
from app.mappers.user_mapper import to_user_filters, to_user_status
from app.schemas.user_schema import (
    UserCreateSchema,
    UserUpdateSchema,
    ChangePasswordSchema,
    UserStatusUpdateSchema
)
from app.models.user import UserRole
from app.utils.response import success_response, paginated_response

# Import DI container. Every call goes through the communication layer
# (Direct/HTTP/gRPC, depending on the deployment mode).
from app.di_container import get_service_communication


@user_bp.route('', methods=['GET'])
@token_required
@role_required([UserRole.ADMIN])
@validate_pagination()
@handle_api_errors('Failed to get users', 'GET_USERS_FAILED')
def get_users():
    """Get user list (Admin only)"""
    result = get_service_communication().get_users(
        page=request.pagination['page'],
        per_page=request.pagination['per_page'],
        **to_user_filters(request.args)
    )
    pagination = result['pagination']
    return paginated_response(
        items=result['items'],
        page=pagination['page'],
        per_page=pagination['per_page'],
        total=pagination['total'],
        message='Users retrieved successfully'
    )


@user_bp.route('/<int:user_id>', methods=['GET'])
@token_required
@owner_required(allow_admin=True)
@handle_api_errors('Failed to get user', 'GET_USER_FAILED')
def get_user(user_id: int):
    """Get user details"""
    user_data = get_service_communication().get_user_by_id(user_id)
    return success_response(data=user_data, message='User retrieved successfully')


@user_bp.route('', methods=['POST'])
@token_required
@role_required([UserRole.ADMIN])
@validate_schema(UserCreateSchema)
@handle_api_errors('Failed to create user', 'CREATE_USER_FAILED')
def create_user():
    """Create user (Admin only)"""
    user_data = get_service_communication().create_user(user_data=request.validated_data)
    return success_response(data=user_data, message='User created successfully', status_code=201)


@user_bp.route('/<int:user_id>', methods=['PUT'])
@token_required
@validate_schema(UserUpdateSchema)
@owner_required(allow_admin=True)
@handle_api_errors('Failed to update user', 'UPDATE_USER_FAILED')
def update_user(user_id: int):
    """Update user information"""
    user_data = get_service_communication().update_user(
        user_id=user_id,
        user_data=request.validated_data
    )
    return success_response(data=user_data, message='User updated successfully')


@user_bp.route('/<int:user_id>', methods=['DELETE'])
@token_required
@role_required([UserRole.ADMIN])
@handle_api_errors('Failed to delete user', 'DELETE_USER_FAILED')
def delete_user(user_id: int):
    """Delete user (Admin only)"""
    get_service_communication().delete_user(user_id=user_id)
    return success_response(message='User deleted successfully')


@user_bp.route('/<int:user_id>/password', methods=['PUT'])
@token_required
@validate_schema(ChangePasswordSchema)
@owner_required()
@handle_api_errors('Failed to change password', 'CHANGE_PASSWORD_FAILED')
def change_password(user_id: int):
    """Change password"""
    data = request.validated_data
    get_service_communication().change_password(
        user_id=user_id,
        old_password=data['old_password'],
        new_password=data['new_password']
    )
    return success_response(message='Password changed successfully')


@user_bp.route('/<int:user_id>/verify', methods=['POST'])
@token_required
@role_required([UserRole.ADMIN])
@handle_api_errors('Failed to verify user', 'VERIFY_USER_FAILED')
def verify_user(user_id: int):
    """Verify user (Admin only)"""
    user_data = get_service_communication().verify_user(user_id=user_id)
    return success_response(data=user_data, message='User verified successfully')


@user_bp.route('/<int:user_id>/status', methods=['PUT'])
@token_required
@role_required([UserRole.ADMIN])
@document_request_body(UserStatusUpdateSchema)
@handle_api_errors('Failed to update user status', 'UPDATE_STATUS_FAILED')
def update_user_status(user_id: int):
    """Update user status (Admin only)"""
    status = to_user_status(request.get_json().get('status'))
    user_data = get_service_communication().update_user_status(
        user_id=user_id,
        status=status.name
    )
    return success_response(data=user_data, message='User status updated successfully')
