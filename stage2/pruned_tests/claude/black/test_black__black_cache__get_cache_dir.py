from pathlib import Path

import pytest

from black import __version__
from black.cache import get_cache_dir


def test_explicit_cache_dir_appends_version():
    base = Path("/some/custom/dir")
    assert get_cache_dir(base) == base / __version__


def test_explicit_cache_dir_ignores_env(monkeypatch):
    monkeypatch.setenv("BLACK_CACHE_DIR", "/from/env")
    base = Path("/explicit")
    assert get_cache_dir(base) == base / __version__


def test_env_var_used_when_no_argument(monkeypatch):
    monkeypatch.setenv("BLACK_CACHE_DIR", "/from/env")
    assert get_cache_dir() == Path("/from/env") / __version__


def test_default_used_without_env(monkeypatch):
    monkeypatch.delenv("BLACK_CACHE_DIR", raising=False)
    result = get_cache_dir()
    assert isinstance(result, Path)
    assert result.name == __version__
    assert "black" in str(result).lower()


def test_returns_path_instance(monkeypatch):
    monkeypatch.setenv("BLACK_CACHE_DIR", "relative/dir")
    result = get_cache_dir()
    assert isinstance(result, Path)
    assert result == Path("relative/dir") / __version__


def test_does_not_create_directory(monkeypatch, tmp_path):
    target = tmp_path / "not_created"
    result = get_cache_dir(target)
    assert not result.exists()
    assert not target.exists()


def test_relative_path_argument():
    assert get_cache_dir(Path(".")) == Path(".") / __version__


def test_string_argument_raises_type_error():
    with pytest.raises(TypeError):
        get_cache_dir("/a/string/path")
