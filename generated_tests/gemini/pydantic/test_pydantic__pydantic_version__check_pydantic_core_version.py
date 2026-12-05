from pydantic.version import check_pydantic_core_version
import pydantic.version
import pytest


def test_check_pydantic_core_version_compatible(monkeypatch):
    """Test that check_pydantic_core_version returns True when versions match."""
    monkeypatch.setattr(pydantic.version, "__pydantic_core_version__", "1.2.3")
    monkeypatch.setattr(pydantic.version, "_COMPATIBLE_PYDANTIC_CORE_VERSION", "1.2.3")
    
    assert check_pydantic_core_version() is True


def test_check_pydantic_core_version_incompatible(monkeypatch):
    """Test that check_pydantic_core_version returns False when versions do not match."""
    monkeypatch.setattr(pydantic.version, "__pydantic_core_version__", "1.2.3")
    monkeypatch.setattr(pydantic.version, "_COMPATIBLE_PYDANTIC_CORE_VERSION", "1.2.4")
    
    assert check_pydantic_core_version() is False


def test_check_pydantic_core_version_edge_cases(monkeypatch):
    """Test edge cases such as empty strings, prerelease tags, or type mismatches."""
    # Empty string vs version
    monkeypatch.setattr(pydantic.version, "__pydantic_core_version__", "")
    monkeypatch.setattr(pydantic.version, "_COMPATIBLE_PYDANTIC_CORE_VERSION", "1.2.3")
    assert check_pydantic_core_version() is False

    # Both empty strings
    monkeypatch.setattr(pydantic.version, "__pydantic_core_version__", "")
    monkeypatch.setattr(pydantic.version, "_COMPATIBLE_PYDANTIC_CORE_VERSION", "")
    assert check_pydantic_core_version() is True

    # Prerelease versions matching
    monkeypatch.setattr(pydantic.version, "__pydantic_core_version__", "2.16.0a1")
    monkeypatch.setattr(pydantic.version, "_COMPATIBLE_PYDANTIC_CORE_VERSION", "2.16.0a1")
    assert check_pydantic_core_version() is True
