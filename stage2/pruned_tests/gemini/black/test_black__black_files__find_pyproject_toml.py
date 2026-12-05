import pytest
from black.files import find_pyproject_toml


def test_find_pyproject_toml_found_in_project_root(tmp_path):
    pyproject = tmp_path / "pyproject.toml"
    pyproject.write_text("[tool.black]\nline-length = 88\n")
    sub = tmp_path / "src"
    sub.mkdir()
    result = find_pyproject_toml((str(sub),))
    assert result == str(pyproject.resolve())


def test_find_pyproject_toml_falls_back_to_user_config(tmp_path, monkeypatch):
    user_cfg = tmp_path / "user_black"
    user_cfg.write_text("[tool.black]\n")
    monkeypatch.setattr("black.files.find_project_root", lambda srcs, stdin=None: (None, None))
    monkeypatch.setattr("black.files.find_user_pyproject_toml", lambda: user_cfg)
    assert find_pyproject_toml((str(tmp_path),)) == str(user_cfg)


def test_find_pyproject_toml_returns_none_when_neither_exists(tmp_path, monkeypatch):
    missing = tmp_path / "missing_user_cfg"
    monkeypatch.setattr("black.files.find_project_root", lambda srcs, stdin=None: (None, None))
    monkeypatch.setattr("black.files.find_user_pyproject_toml", lambda: missing)
    assert find_pyproject_toml((str(tmp_path),)) is None


def test_find_pyproject_toml_handles_permission_error(tmp_path, monkeypatch):
    def raise_perm():
        raise PermissionError("denied")

    monkeypatch.setattr("black.files.find_project_root", lambda srcs, stdin=None: (None, None))
    monkeypatch.setattr("black.files.find_user_pyproject_toml", raise_perm)
    assert find_pyproject_toml((str(tmp_path),)) is None


def test_find_pyproject_toml_handles_runtime_error(tmp_path, monkeypatch):
    def raise_rt():
        raise RuntimeError("no home")

    monkeypatch.setattr("black.files.find_project_root", lambda srcs, stdin=None: (None, None))
    monkeypatch.setattr("black.files.find_user_pyproject_toml", raise_rt)
    assert find_pyproject_toml((str(tmp_path),)) is None
