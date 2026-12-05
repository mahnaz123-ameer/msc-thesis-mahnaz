import sys
from pathlib import Path

import pytest

from black.files import find_user_pyproject_toml


@pytest.fixture(autouse=True)
def clear_cache():
    find_user_pyproject_toml.cache_clear()
    yield
    find_user_pyproject_toml.cache_clear()


def test_uses_xdg_config_home(monkeypatch, tmp_path):
    monkeypatch.setattr(sys, "platform", "linux")
    monkeypatch.setenv("XDG_CONFIG_HOME", str(tmp_path))
    result = find_user_pyproject_toml()
    assert result == (tmp_path / "black").resolve()


def test_default_config_dir_without_xdg(monkeypatch, tmp_path):
    monkeypatch.setattr(sys, "platform", "linux")
    monkeypatch.delenv("XDG_CONFIG_HOME", raising=False)
    monkeypatch.setenv("HOME", str(tmp_path))
    result = find_user_pyproject_toml()
    assert result == (tmp_path / ".config" / "black").resolve()


def test_xdg_with_tilde_is_expanded(monkeypatch, tmp_path):
    monkeypatch.setattr(sys, "platform", "linux")
    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.setenv("XDG_CONFIG_HOME", "~/cfg")
    result = find_user_pyproject_toml()
    assert result == (tmp_path / "cfg" / "black").resolve()


def test_windows_uses_home_dot_black(monkeypatch, tmp_path):
    monkeypatch.setattr(sys, "platform", "win32")
    monkeypatch.setattr(Path, "home", classmethod(lambda cls: tmp_path))
    result = find_user_pyproject_toml()
    assert result.name == ".black"
    assert result.parent == tmp_path.resolve()


def test_returns_absolute_path(monkeypatch, tmp_path):
    monkeypatch.setattr(sys, "platform", "linux")
    monkeypatch.setenv("XDG_CONFIG_HOME", str(tmp_path))
    result = find_user_pyproject_toml()
    assert isinstance(result, Path)
    assert result.is_absolute()


def test_result_is_cached(monkeypatch, tmp_path):
    monkeypatch.setattr(sys, "platform", "linux")
    monkeypatch.setenv("XDG_CONFIG_HOME", str(tmp_path / "a"))
    first = find_user_pyproject_toml()
    monkeypatch.setenv("XDG_CONFIG_HOME", str(tmp_path / "b"))
    second = find_user_pyproject_toml()
    assert first == second


def test_windows_without_home_raises_runtime_error(monkeypatch):
    monkeypatch.setattr(sys, "platform", "win32")

    def no_home(cls):
        raise RuntimeError("Could not determine home directory.")

    monkeypatch.setattr(Path, "home", classmethod(no_home))
    with pytest.raises(RuntimeError):
        find_user_pyproject_toml()


def test_takes_no_arguments():
    with pytest.raises(TypeError):
        find_user_pyproject_toml("x")
