import os
import sys

import pytest
from flask.cli import prepare_import


@pytest.fixture(autouse=True)
def restore_sys_path(monkeypatch):
    monkeypatch.setattr(sys, "path", list(sys.path))


def real(p):
    return os.path.realpath(str(p))


def test_simple_module_file(tmp_path):
    f = tmp_path / "app.py"
    f.write_text("")
    assert prepare_import(str(f)) == "app"
    assert sys.path[0] == real(tmp_path)


def test_module_without_extension(tmp_path):
    (tmp_path / "app.py").write_text("")
    assert prepare_import(str(tmp_path / "app")) == "app"


def test_non_py_extension_kept(tmp_path):
    f = tmp_path / "app.txt"
    f.write_text("")
    assert prepare_import(str(f)) == "app.txt"


def test_package_directory(tmp_path):
    pkg = tmp_path / "mypkg"
    pkg.mkdir()
    (pkg / "__init__.py").write_text("")
    assert prepare_import(str(pkg)) == "mypkg"
    assert sys.path[0] == real(tmp_path)


def test_package_init_file(tmp_path):
    pkg = tmp_path / "mypkg"
    pkg.mkdir()
    (pkg / "__init__.py").write_text("")
    assert prepare_import(str(pkg / "__init__.py")) == "mypkg"


def test_module_inside_package(tmp_path):
    pkg = tmp_path / "mypkg"
    pkg.mkdir()
    (pkg / "__init__.py").write_text("")
    (pkg / "app.py").write_text("")
    assert prepare_import(str(pkg / "app.py")) == "mypkg.app"
    assert sys.path[0] == real(tmp_path)


def test_nested_packages(tmp_path):
    a = tmp_path / "a"
    b = a / "b"
    b.mkdir(parents=True)
    (a / "__init__.py").write_text("")
    (b / "__init__.py").write_text("")
    (b / "c.py").write_text("")
    assert prepare_import(str(b / "c.py")) == "a.b.c"
    assert sys.path[0] == real(tmp_path)


def test_directory_without_init_stops(tmp_path):
    outer = tmp_path / "outer"
    inner = outer / "inner"
    inner.mkdir(parents=True)
    (inner / "__init__.py").write_text("")
    (inner / "mod.py").write_text("")
    assert prepare_import(str(inner / "mod.py")) == "inner.mod"
    assert sys.path[0] == real(outer)


def test_path_not_duplicated(tmp_path):
    (tmp_path / "app.py").write_text("")
    prepare_import(str(tmp_path / "app.py"))
    length = len(sys.path)
    prepare_import(str(tmp_path / "app.py"))
    assert len(sys.path) == length
    assert sys.path[0] == real(tmp_path)


def test_relative_path(tmp_path, monkeypatch):
    (tmp_path / "hello.py").write_text("")
    monkeypatch.chdir(tmp_path)
    assert prepare_import("hello.py") == "hello"
    assert sys.path[0] == real(tmp_path)


def test_nonexistent_file_still_returns_name(tmp_path):
    assert prepare_import(str(tmp_path / "ghost.py")) == "ghost"


def test_none_raises():
    with pytest.raises(TypeError):
        prepare_import(None)
