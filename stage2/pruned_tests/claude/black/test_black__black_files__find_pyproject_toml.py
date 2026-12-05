from pathlib import Path

import pytest

import black.files
from black.files import find_pyproject_toml


@pytest.fixture
def no_user_config(tmp_path, monkeypatch):
    missing = tmp_path / "user_cfg_does_not_exist" / "black"
    monkeypatch.setattr(black.files, "find_user_pyproject_toml", lambda: missing)
    return missing


def test_finds_pyproject_in_project_root(tmp_path, no_user_config):
    root = (tmp_path / "proj").resolve()
    root.mkdir()
    (root / ".git").mkdir()
    pp = root / "pyproject.toml"
    pp.write_text("[tool.black]\n")
    sub = root / "src"
    sub.mkdir()
    assert find_pyproject_toml((str(sub),)) == str(pp)


def test_returns_string(tmp_path, no_user_config):
    root = (tmp_path / "proj").resolve()
    root.mkdir()
    (root / "pyproject.toml").write_text("[tool.black]\n")
    result = find_pyproject_toml((str(root),))
    assert isinstance(result, str)


def test_no_pyproject_and_no_user_config_returns_none(tmp_path, no_user_config):
    root = (tmp_path / "proj").resolve()
    root.mkdir()
    (root / ".git").mkdir()
    assert find_pyproject_toml((str(root),)) is None


def test_falls_back_to_user_config(tmp_path, monkeypatch):
    root = (tmp_path / "proj").resolve()
    root.mkdir()
    (root / ".git").mkdir()
    user = tmp_path / "user_black.toml"
    user.write_text("[tool.black]\n")
    monkeypatch.setattr(black.files, "find_user_pyproject_toml", lambda: user)
    assert find_pyproject_toml((str(root),)) == str(user)


def test_project_config_preferred_over_user(tmp_path, monkeypatch):
    root = (tmp_path / "proj").resolve()
    root.mkdir()
    (root / ".git").mkdir()
    pp = root / "pyproject.toml"
    pp.write_text("[tool.black]\n")
    user = tmp_path / "user_black.toml"
    user.write_text("[tool.black]\n")
    monkeypatch.setattr(black.files, "find_user_pyproject_toml", lambda: user)
    assert find_pyproject_toml((str(root),)) == str(pp)


def test_pyproject_is_directory_not_file(tmp_path, no_user_config):
    root = (tmp_path / "proj").resolve()
    root.mkdir()
    (root / ".git").mkdir()
    (root / "pyproject.toml").mkdir()
    assert find_pyproject_toml((str(root),)) is None


def test_permission_error_on_user_config_returns_none(tmp_path, monkeypatch):
    root = (tmp_path / "proj").resolve()
    root.mkdir()
    (root / ".git").mkdir()

    def raise_perm():
        raise PermissionError("denied")

    monkeypatch.setattr(black.files, "find_user_pyproject_toml", raise_perm)
    assert find_pyproject_toml((str(root),)) is None


def test_runtime_error_on_user_config_returns_none(tmp_path, monkeypatch):
    root = (tmp_path / "proj").resolve()
    root.mkdir()
    (root / ".git").mkdir()

    def raise_rt():
        raise RuntimeError("no home")

    monkeypatch.setattr(black.files, "find_user_pyproject_toml", raise_rt)
    assert find_pyproject_toml((str(root),)) is None


def test_other_errors_propagate(tmp_path, monkeypatch):
    root = (tmp_path / "proj").resolve()
    root.mkdir()
    (root / ".git").mkdir()

    def raise_other():
        raise ValueError("bad")

    monkeypatch.setattr(black.files, "find_user_pyproject_toml", raise_other)
    with pytest.raises(ValueError):
        find_pyproject_toml((str(root),))


def test_stdin_filename_used(tmp_path, no_user_config):
    root = (tmp_path / "proj").resolve()
    root.mkdir()
    (root / ".git").mkdir()
    pp = root / "pyproject.toml"
    pp.write_text("[tool.black]\n")
    result = find_pyproject_toml(("-",), stdin_filename=str(root / "a.py"))
    assert result == str(pp)
