import pytest

import pydantic.version as version_module
from pydantic.version import check_pydantic_core_version


def test_returns_bool():
    assert isinstance(check_pydantic_core_version(), bool)


def test_installed_versions_are_compatible():
    assert check_pydantic_core_version() is True


def test_returns_true_when_versions_match(monkeypatch):
    monkeypatch.setattr(version_module, "__pydantic_core_version__", "9.9.9")
    monkeypatch.setattr(version_module, "_COMPATIBLE_PYDANTIC_CORE_VERSION", "9.9.9")
    assert check_pydantic_core_version() is True


def test_returns_false_when_versions_differ(monkeypatch):
    monkeypatch.setattr(version_module, "__pydantic_core_version__", "1.0.0")
    monkeypatch.setattr(version_module, "_COMPATIBLE_PYDANTIC_CORE_VERSION", "2.0.0")
    assert check_pydantic_core_version() is False


def test_comparison_is_exact_string_match(monkeypatch):
    monkeypatch.setattr(version_module, "__pydantic_core_version__", "2.0")
    monkeypatch.setattr(version_module, "_COMPATIBLE_PYDANTIC_CORE_VERSION", "2.0.0")
    assert check_pydantic_core_version() is False


def test_empty_installed_version_is_incompatible(monkeypatch):
    monkeypatch.setattr(version_module, "__pydantic_core_version__", "")
    assert check_pydantic_core_version() is False


def test_arguments_raise_type_error():
    with pytest.raises(TypeError):
        check_pydantic_core_version("2.0.0")
