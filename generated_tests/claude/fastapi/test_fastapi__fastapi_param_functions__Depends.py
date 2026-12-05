import pytest

from fastapi import params
from fastapi.param_functions import Depends


def get_db():
    return "db"


async def get_async_user():
    return "user"


def test_returns_depends_instance():
    dep = Depends(get_db)
    assert isinstance(dep, params.Depends)


def test_dependency_is_stored():
    assert Depends(get_db).dependency is get_db


def test_async_dependency_is_stored():
    assert Depends(get_async_user).dependency is get_async_user


def test_no_dependency_defaults_to_none():
    assert Depends().dependency is None


def test_use_cache_default_true():
    assert Depends(get_db).use_cache is True


def test_use_cache_false():
    assert Depends(get_db, use_cache=False).use_cache is False


def test_scope_default_none():
    assert Depends(get_db).scope is None


@pytest.mark.parametrize("scope", ["function", "request"])
def test_scope_values(scope):
    assert Depends(get_db, scope=scope).scope == scope


def test_max_concurrency_default_none():
    assert Depends(get_db).max_concurrency is None


def test_max_concurrency_positive_value():
    assert Depends(get_db, max_concurrency=5).max_concurrency == 5


def test_class_as_dependency():
    class Service:
        pass

    assert Depends(Service).dependency is Service


def test_lambda_as_dependency():
    fn = lambda: 1  # noqa: E731
    assert Depends(fn).dependency is fn


def test_each_call_creates_new_object():
    assert Depends(get_db) is not Depends(get_db)


def test_is_not_security():
    assert not isinstance(Depends(get_db), params.Security)


def test_keyword_only_options():
    with pytest.raises(TypeError):
        Depends(get_db, False)


def test_unknown_keyword_raises_type_error():
    with pytest.raises(TypeError):
        Depends(get_db, not_a_real_argument=True)


@pytest.mark.parametrize("value", [0, -1])
def test_non_positive_max_concurrency_rejected(value):
    with pytest.raises((ValueError, TypeError)):
        Depends(get_db, max_concurrency=value)
