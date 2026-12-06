from fastapi.param_functions import Security
import pytest


def dummy_dependency():
    return "user"


def test_security_default_arguments():
    sec = Security()
    assert sec.dependency is None
    assert sec.scopes is None
    assert sec.use_cache is True


def test_security_with_dependency():
    sec = Security(dependency=dummy_dependency)
    assert sec.dependency is dummy_dependency
    assert sec.scopes is None
    assert sec.use_cache is True


def test_security_with_scopes():
    sec = Security(scopes=["read:items", "write:items"])
    assert sec.dependency is None
    assert sec.scopes == ["read:items", "write:items"]
    assert sec.use_cache is True


def test_security_with_use_cache_false():
    sec = Security(dependency=dummy_dependency, use_cache=False)
    assert sec.dependency is dummy_dependency
    assert sec.scopes is None
    assert sec.use_cache is False


def test_security_all_arguments():
    scopes = ["admin"]
    sec = Security(dependency=dummy_dependency, scopes=scopes, use_cache=False)
    assert sec.dependency is dummy_dependency
    assert sec.scopes == scopes
    assert sec.use_cache is False


def test_security_invalid_argument_type():
    # FastAPI params typically accept any callable or bool/sequence, but we can test edge cases
    # like passing unexpected types if the underlying implementation permits or raises.
    # Here we ensure it handles non-standard inputs or passes them through as expected.
    sec = Security(dependency="not-a-callable", scopes="not-a-list", use_cache=True)
    assert sec.dependency == "not-a-callable"
    assert sec.scopes == "not-a-list"
    assert sec.use_cache is True
