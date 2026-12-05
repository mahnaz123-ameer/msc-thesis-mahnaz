import os
import sys
from unittest.mock import patch
import pytest
from flask.cli import prepare_import


def test_prepare_import_simple_module():
    fake_sys_path = ["/existing"]
    with (
        patch("os.path.realpath", return_value="/work/app.py"),
        patch("os.path.exists", return_value=False),
        patch.object(sys, "path", fake_sys_path),
    ):
        mod = prepare_import("app.py")
    assert mod == "app"
    assert fake_sys_path[0] == "/work"


def test_prepare_import_package_init():
    fake_sys_path = ["/existing"]

    with (
        patch("os.path.realpath", return_value="/work/mypkg/__init__.py"),
        patch("os.path.exists", return_value=False),
        patch.object(sys, "path", fake_sys_path),
    ):
        mod = prepare_import("/work/mypkg/__init__.py")
    assert mod == "mypkg"
    assert fake_sys_path[0] == "/work"


def test_prepare_import_nested_package_module():
    fake_sys_path = ["/existing"]
    pkg_inits = {
        os.path.join("/root/pkg/sub", "__init__.py"),
        os.path.join("/root/pkg", "__init__.py"),
    }

    with (
        patch("os.path.realpath", return_value="/root/pkg/sub/mod.py"),
        patch("os.path.exists", side_effect=lambda p: p in pkg_inits),
        patch.object(sys, "path", fake_sys_path),
    ):
        mod = prepare_import("/root/pkg/sub/mod.py")
    assert mod == "pkg.sub.mod"
    assert fake_sys_path[0] == "/root"


def test_prepare_import_does_not_duplicate_sys_path_zero():
    fake_sys_path = ["/work"]
    with (
        patch("os.path.realpath", return_value="/work/app.py"),
        patch("os.path.exists", return_value=False),
        patch.object(sys, "path", fake_sys_path),
    ):
        mod = prepare_import("/work/app.py")
    assert mod == "app"
    assert fake_sys_path == ["/work"]


def test_prepare_import_invalid_type():
    with pytest.raises(TypeError):
        prepare_import(None)
