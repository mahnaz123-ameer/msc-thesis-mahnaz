from pathlib import Path
import sys
import pytest

from black.files import find_user_pyproject_toml


@pytest.fixture(autouse=True)
def clear_lru_cache():
    """Clear the lru_cache of find_user_pyproject_toml before and after each test."""
    find_user_pyproject_toml.cache_clear()
    yield
    find_user_pyproject_toml.cache_clear()


def test_find_user_pyproject_toml_windows(monkeypatch, tmp_path):
    """Test find_user_pyproject_toml behavior on Windows (win32)."""
    monkeypatch.setattr(sys, "platform", "win32")
    monkeypatch.setattr(Path, "home", lambda: tmp_path)

    # Mock _cached_resolve if needed, or let it run on the tmp_path (which exists)
    result = find_user_pyproject_toml()
    expected = tmp_path / ".black"
    
    # Since the path might be resolved (e.g., absolute path), check equality
    assert result == expected.resolve()


def test_find_user_pyproject_toml_unix_default(monkeypatch, tmp_path):
    """Test find_user_pyproject_toml behavior on Unix using default ~/.config."""
    monkeypatch.setattr(sys, "platform", "linux")
    monkeypatch.delenv("XDG_CONFIG_HOME", raising=False)
    monkeypatch.setattr(Path, "home", lambda: tmp_path)

    result = find_user_pyproject_toml()
    expected = tmp_path / ".config" / "black"
    
    assert result == expected.resolve()


def test_find_user_pyproject_toml_unix_xdg_config_home(monkeypatch, tmp_path):
    """Test find_user_pyproject_toml behavior on Unix using XDG_CONFIG_HOME environment variable."""
    monkeypatch.setattr(sys, "platform", "linux")
    xdg_path = tmp_path / "custom_xdg"
    monkeypatch.setenv("XDG_CONFIG_HOME", str(xdg_path))
    monkeypatch.setattr(Path, "home", lambda: tmp_path)

    result = find_user_pyproject_toml()
    expected = xdg_path / "black"
    
    assert result == expected.resolve()


def test_find_user_pyproject_toml_no_home_dir(monkeypatch):
    """Test that RuntimeError is raised if the user has no home directory."""
    def mock_home():
        raise RuntimeError("No home directory found")

    monkeypatch.setattr(Path, "home", mock_home)

    with pytest.raises(RuntimeError):
        find_user_pyproject_toml()


def test_find_user_pyproject_toml_permission_error(monkeypatch):
    """Test that PermissionError is raised if the process cannot access the home directory."""
    def mock_home():
        raise PermissionError("Access denied")

    monkeypatch.setattr(Path, "home", mock_home)

    with pytest.raises(PermissionError):
        find_user_pyproject_toml()


def test_find_user_pyproject_toml_caching(monkeypatch, tmp_path):
    """Test that the function utilizes lru_cache and returns the exact same object/result."""
    monkeypatch.setattr(sys, "platform", "linux")
    monkeypatch.delenv("XDG_CONFIG_HOME", raising=False)
    monkeypatch.setattr(Path, "home", lambda: tmp_path)

    first_call = find_user_pyproject_toml()
    
    # Change home mock to prove cache is used (it should not call Path.home() again or change result)
    monkeypatch.setattr(Path, "home", lambda: tmp_path / "different")
    
    second_call = find_user_pyproject_toml()
    
    assert first_call is second_call
    assert first_call == (tmp_path / ".config" / "black").resolve()
