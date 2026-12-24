"""Mappers between request/response values and domain values."""
from types import SimpleNamespace

import pytest

from app.mappers.token_mapper import to_token_list
from app.mappers.user_mapper import to_user_filters, to_user_status
from app.models.user import UserRole, UserStatus
from app.utils.exceptions import APIException


def test_filters_are_case_insensitive_and_optional():
    assert to_user_filters({}) == {}
    assert to_user_filters({'role': '', 'status': ''}) == {}
    assert to_user_filters({'role': 'admin', 'status': 'Active'}) == {
        'role': UserRole.ADMIN, 'status': UserStatus.ACTIVE
    }


@pytest.mark.parametrize('args,code,key,enum_class', [
    ({'role': 'king'}, 'INVALID_ROLE', 'valid_roles', UserRole),
    ({'status': 'asleep'}, 'INVALID_STATUS', 'valid_statuses', UserStatus),
])
def test_unknown_filter_lists_the_valid_values(args, code, key, enum_class):
    with pytest.raises(APIException) as e:
        to_user_filters(args)
    assert (e.value.status_code, e.value.error_code) == (400, code)
    assert e.value.details == {key: [m.name for m in enum_class]}


def test_status_value():
    assert to_user_status('suspended') is UserStatus.SUSPENDED


@pytest.mark.parametrize('value,message', [
    (None, 'Status is required'), ('', 'Status is required'), ('asleep', 'Invalid status: asleep')
])
def test_bad_status_is_a_validation_error(value, message):
    with pytest.raises(APIException) as e:
        to_user_status(value)
    assert (e.value.status_code, e.value.error_code, e.value.message) == (
        400, 'VALIDATION_ERROR', message)


def test_tokens_from_either_transport():
    token = SimpleNamespace(toDict=lambda: {'id': 1})
    assert to_token_list([token, {'id': 2}]) == [{'id': 1}, {'id': 2}]
    assert to_token_list([]) == to_token_list(None) == []
