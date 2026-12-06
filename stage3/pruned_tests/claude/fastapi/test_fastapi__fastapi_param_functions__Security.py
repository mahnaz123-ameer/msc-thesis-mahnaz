import pytest

from fastapi import params
from fastapi.param_functions import Security


def get_current_user():
    return "user"


def test_returns_security_instance():
    sec = Security(get_current_user)
    assert isinstance(sec, params.Security)


def test_security_is_depends_subclass():
    assert isinstance(Security(get_current_user), params.Depends)


def test_dependency_is_stored():
    assert Security(get_current_user).dependency is get_current_user


def test_no_dependency_defaults_to_none():
    assert Security().dependency is None


def test_scopes_default_empty():
    assert list(Security(get_current_user).scopes or []) == []


def test_scopes_are_stored():
    sec = Security(get_current_user, scopes=["items", "users:read"])
    assert list(sec.scopes) == ["items", "users:read"]


def test_scopes_tuple_accepted():
    sec = Security(get_current_user, scopes=("me",))
    assert list(sec.scopes) == ["me"]


def test_empty_scopes_list():
    assert list(Security(get_current_user, scopes=[]).scopes or []) == []


def test_use_cache_default_true():
    assert Security(get_current_user).use_cache is True


def test_use_cache_false():
    assert Security(get_current_user, use_cache=False).use_cache is False


def test_each_call_creates_new_object():
    assert Security(get_current_user) is not Security(get_current_user)


def test_scopes_keyword_only():
    with pytest.raises(TypeError):
        Security(get_current_user, ["items"])


def test_unknown_keyword_raises_type_error():
    with pytest.raises(TypeError):
        Security(get_current_user, not_a_real_argument=1)
