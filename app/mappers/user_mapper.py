"""
User Mapper
Request values to user domain values
"""
from enum import Enum
from typing import Any, Dict, Mapping, Optional, Type, TypeVar

from app.models.user import UserRole, UserStatus
from app.utils.exceptions import APIException, ValidationError

E = TypeVar('E', bound=Enum)


def _parse_filter(enum_class: Type[E], value: str, label: str, plural: str) -> E:
    try:
        return enum_class[value.upper()]
    except KeyError:
        raise APIException(
            message=f'Invalid {label}: {value}',
            status_code=400,
            error_code=f'INVALID_{label.upper()}',
            details={f'valid_{plural}': [member.name for member in enum_class]}
        ) from None


def to_user_filters(args: Mapping[str, str]) -> Dict[str, Enum]:
    """Query string (`role`, `status`) to filters; an empty value means no filter."""
    filters: Dict[str, Enum] = {}
    if args.get('role'):
        filters['role'] = _parse_filter(UserRole, args['role'], 'role', 'roles')
    if args.get('status'):
        filters['status'] = _parse_filter(UserStatus, args['status'], 'status', 'statuses')
    return filters


def to_user_status(value: Optional[Any]) -> UserStatus:
    """The `status` field of a request body to a UserStatus."""
    if not value:
        raise ValidationError('Status is required')
    try:
        return UserStatus[value.upper()]
    except KeyError:
        raise ValidationError(f'Invalid status: {value}') from None
