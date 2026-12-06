from pathlib import Path

import pytest

from black.files import find_project_root


def test_git_directory_marks_root(tmp_path):
    root = tmp_path.resolve()
    (root / ".git").mkdir()
    sub = root / "a" / "b"
    sub.mkdir(parents=True)
    f = sub / "x.py"
    f.write_text("")
    path, method = find_project_root((str(f),))
    assert path == root
    assert method == ".git directory"


def test_git_file_marks_root(tmp_path):
    root = tmp_path.resolve()
    (root / ".git").write_text("gitdir: elsewhere")
    sub = root / "pkg"
    sub.mkdir()
    path, method = find_project_root((str(sub),))
    assert path == root


def test_hg_directory_marks_root(tmp_path):
    root = tmp_path.resolve()
    (root / ".hg").mkdir()
    sub = root / "src"
    sub.mkdir()
    path, method = find_project_root((str(sub),))
    assert path == root
    assert method == ".hg directory"


def test_pyproject_with_tool_black(tmp_path):
    root = tmp_path.resolve()
    (root / "pyproject.toml").write_text("[tool.black]\nline-length = 100\n")
    sub = root / "src"
    sub.mkdir()
    path, method = find_project_root((str(sub),))
    assert path == root
    assert "pyproject.toml" in method


def test_pyproject_without_tool_black_ignored(tmp_path):
    root = tmp_path.resolve()
    (root / ".git").mkdir()
    inner = root / "inner"
    inner.mkdir()
    (inner / "pyproject.toml").write_text("[tool.other]\nx = 1\n")
    path, method = find_project_root((str(inner),))
    assert path == root
    assert method == ".git directory"


def test_nearest_marker_wins(tmp_path):
    root = tmp_path.resolve()
    (root / ".git").mkdir()
    inner = root / "inner"
    inner.mkdir()
    (inner / ".git").mkdir()
    path, _ = find_project_root((str(inner / "x.py"),))
    assert path == inner


def test_common_parent_of_multiple_srcs(tmp_path):
    root = tmp_path.resolve()
    (root / ".git").mkdir()
    a = root / "a"
    b = root / "b"
    a.mkdir()
    b.mkdir()
    (a / ".git").mkdir()
    path, _ = find_project_root((str(a), str(b)))
    assert path == root


def test_stdin_filename_replaces_dash(tmp_path):
    root = tmp_path.resolve()
    (root / ".git").mkdir()
    sub = root / "s"
    sub.mkdir()
    path, method = find_project_root(("-",), stdin_filename=str(sub / "f.py"))
    assert path == root
    assert method == ".git directory"


def test_empty_srcs_uses_cwd(tmp_path, monkeypatch):
    root = tmp_path.resolve()
    (root / ".git").mkdir()
    sub = root / "cwd"
    sub.mkdir()
    monkeypatch.chdir(sub)
    path, _ = find_project_root(())
    assert path == root


def test_relative_src_resolved_against_cwd(tmp_path, monkeypatch):
    root = tmp_path.resolve()
    (root / ".hg").mkdir()
    monkeypatch.chdir(root)
    path, method = find_project_root(("some/rel.py",))
    assert path == root
    assert method == ".hg directory"


def test_accepts_path_objects(tmp_path):
    root = tmp_path.resolve()
    (root / ".git").mkdir()
    path, _ = find_project_root((root / "x.py",))
    assert path == root


def test_returns_tuple_of_two(tmp_path):
    root = tmp_path.resolve()
    (root / ".git").mkdir()
    result = find_project_root((str(root),))
    assert isinstance(result, tuple)
    assert len(result) == 2
    assert isinstance(result[0], Path)
    assert isinstance(result[1], str)


def test_no_marker_returns_filesystem_root_or_ancestor(tmp_path):
    root = tmp_path.resolve()
    sub = root / "nomarker"
    sub.mkdir()
    path, method = find_project_root((str(sub),))
    assert path is not None
    # the root must be an ancestor (or the source itself)
    assert path == sub or path in sub.parents
