from pathlib import Path
import pytest
from black.files import find_project_root


def test_find_project_root_with_git_dir(tmp_path):
    (tmp_path / ".git").mkdir()
    sub = tmp_path / "a" / "b"
    sub.mkdir(parents=True)
    f = sub / "mod.py"
    f.write_text("x = 1\n")
    root, method = find_project_root([f])
    assert root == tmp_path.resolve()
    assert method == ".git directory"


def test_find_project_root_with_pyproject_tool_black(tmp_path):
    (tmp_path / "pyproject.toml").write_text("[tool.black]\nline-length = 88\n")
    f = tmp_path / "pkg" / "mod.py"
    f.parent.mkdir()
    f.write_text("")
    root, method = find_project_root([str(f)])
    assert root == tmp_path.resolve()
    assert method == "pyproject.toml"


def test_find_project_root_ignores_pyproject_without_tool_black(tmp_path):
    (tmp_path / "pyproject.toml").write_text("[project]\nname = 'demo'\n")
    f = tmp_path / "mod.py"
    f.write_text("")
    root, method = find_project_root([f])
    assert root != tmp_path.resolve() or method != "pyproject.toml"


def test_find_project_root_stdin_filename(tmp_path):
    (tmp_path / ".hg").mkdir()
    target = tmp_path / "stdin.py"
    root, method = find_project_root(["-"], stdin_filename=str(target))
    assert root == tmp_path.resolve()
    assert method == ".hg directory"


def test_find_project_root_empty_srcs_uses_cwd(tmp_path, monkeypatch):
    (tmp_path / ".git").mkdir()
    monkeypatch.chdir(tmp_path)
    root, method = find_project_root([])
    assert root == tmp_path.resolve()
    assert method == ".git directory"


def test_find_project_root_invalid_srcs_type():
    with pytest.raises(TypeError):
        find_project_root([None])  # type: ignore[list-item]
