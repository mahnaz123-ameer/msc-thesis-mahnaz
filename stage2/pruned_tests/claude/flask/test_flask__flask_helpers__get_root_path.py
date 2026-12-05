import os
import sys
import types

import pytest

from flask.helpers import get_root_path


def test_stdlib_module_already_imported():
    import json

    assert get_root_path("json") == os.path.dirname(os.path.abspath(json.__file__))


def test_single_file_module():
    import string

    assert get_root_path("string") == os.path.dirname(os.path.abspath(string.__file__))


def test_flask_package():
    import flask

    assert get_root_path("flask") == os.path.dirname(os.path.abspath(flask.__file__))


def test_this_test_module():
    assert get_root_path(__name__) == os.path.dirname(os.path.abspath(__file__))


def test_unknown_module_returns_cwd():
    assert get_root_path("definitely_not_a_module_xyz_123") == os.getcwd()


def test_unknown_module_uses_current_cwd(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assert get_root_path("no_such_module_abc_987") == os.getcwd()


def test_module_without_file_and_no_spec_returns_cwd(monkeypatch):
    mod = types.ModuleType("fake_mod_no_file_xyz")
    monkeypatch.setitem(sys.modules, "fake_mod_no_file_xyz", mod)
    # In sys.modules without __file__ and find_spec raises ValueError (no __spec__)
    assert get_root_path("fake_mod_no_file_xyz") == os.getcwd()


def test_module_with_file_attribute(monkeypatch, tmp_path):
    mod = types.ModuleType("fake_mod_with_file")
    mod.__file__ = str(tmp_path / "pkg" / "fake_mod_with_file.py")
    monkeypatch.setitem(sys.modules, "fake_mod_with_file", mod)
    assert get_root_path("fake_mod_with_file") == str(tmp_path / "pkg")


def test_module_with_relative_file_made_absolute(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    mod = types.ModuleType("fake_rel_mod")
    mod.__file__ = os.path.join("sub", "fake_rel_mod.py")
    monkeypatch.setitem(sys.modules, "fake_rel_mod", mod)
    assert get_root_path("fake_rel_mod") == os.path.join(str(tmp_path), "sub")


def test_unimported_module_from_path(tmp_path, monkeypatch):
    (tmp_path / "my_unimported_mod_q.py").write_text("X = 1\n")
    monkeypatch.syspath_prepend(str(tmp_path))
    sys.modules.pop("my_unimported_mod_q", None)
    assert get_root_path("my_unimported_mod_q") == str(tmp_path)
    assert "my_unimported_mod_q" not in sys.modules


def test_unimported_package_from_path(tmp_path, monkeypatch):
    pkg = tmp_path / "my_unimported_pkg_q"
    pkg.mkdir()
    (pkg / "__init__.py").write_text("")
    monkeypatch.syspath_prepend(str(tmp_path))
    sys.modules.pop("my_unimported_pkg_q", None)
    assert get_root_path("my_unimported_pkg_q") == str(pkg)


def test_namespace_package_raises(tmp_path, monkeypatch):
    ns = tmp_path / "my_ns_pkg_q"
    ns.mkdir()
    monkeypatch.syspath_prepend(str(tmp_path))
    sys.modules.pop("my_ns_pkg_q", None)
    with pytest.raises(RuntimeError):
        get_root_path("my_ns_pkg_q")


def test_builtin_module_returns_cwd():
    # builtin modules like sys have no __file__ and loader has no get_filename
    with pytest.raises(RuntimeError):
        get_root_path("sys")


def test_returns_absolute_path():
    assert os.path.isabs(get_root_path("os"))
