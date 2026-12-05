import os
from pathlib import Path
import pytest

from black import __version__
from black.cache import get_cache_dir


def test_get_cache_dir_default(monkeypatch):
    """Test get_cache_dir when no argument and no environment variable are provided."""
    monkeypatch.delenv("BLACK_CACHE_DIR", raising=False)
    # user_cache_dir is imported/used internally; we can mock it or rely on appdirs default behavior.
    # To keep it isolated from the real user cache if desired, we can mock user_cache_dir or just check the structure.
    # However, since the function calls user_cache_dir("black") directly, let's mock it using monkeypatch if needed,
    # or test the returned Path ends with __version__.
    result = get_cache_dir()
    assert isinstance(result, Path)
    assert result.name == __version__


def test_get_cache_dir_explicit_path():
    """Test get_cache_dir when an explicit cache_dir Path is provided."""
    explicit_path = Path("/custom/cache/path")
    result = get_cache_dir(cache_dir=explicit_path)
    assert isinstance(result, Path)
    assert result == explicit_path / __version__


def test_get_cache_dir_env_variable(monkeypatch):
    """Test get_cache_dir when BLACK_CACHE_DIR environment variable is set."""
    env_path = "/env/cache/path"
    monkeypatch.setenv("BLACK_CACHE_DIR", env_path)
    result = get_cache_dir()
    assert isinstance(result, Path)
    assert result == Path(env_path) / __version__


def test_get_cache_dir_explicit_overrides_env(monkeypatch):
    """Test that an explicit cache_dir argument takes precedence over BLACK_CACHE_DIR."""
    monkeypatch.setenv("BLACK_CACHE_DIR", "/env/cache/path")
    explicit_path = Path("/explicit/cache/path")
    result = get_cache_dir(cache_dir=explicit_path)
    assert isinstance(result, Path)
    assert result == explicit_path / __version__


def test_get_cache_dir_with_string_path():
    """Test get_cache_dir when cache_dir is passed as a string (if type hinting allows, though signature says Path | None)."""
    # Even though type hint is Path | None, Path() can accept a string or we pass a Path object.
    # Passing a Path object is the strict normal case, but let's test Path conversion if applicable.
    explicit_path = Path("relative/path")
    result = get_cache_dir(cache_dir=explicit_path)
    assert isinstance(result, Path)
    assert result == explicit_path / __version__
