import os
import sys
from unittest.mock import patch
from flask.sansio.scaffold import find_package


def test_find_package_system_prefix():
    with (
        patch.object(sys, "prefix", "/usr/local"),
        patch("flask.sansio.scaffold._find_package_path", return_value="/usr/local/lib/python3.11/mypkg"),
    ):
        prefix, pkg_path = find_package("mypkg")
    assert prefix == os.path.abspath("/usr/local")
    assert pkg_path == "/usr/local/lib/python3.11/mypkg"


def test_find_package_virtualenv_unix():
    with (
        patch.object(sys, "prefix", "/sys_py"),
        patch(
            "flask.sansio.scaffold._find_package_path",
            return_value="/envs/venv/lib/python3.11/site-packages",
        ),
    ):
        prefix, pkg_path = find_package("mypkg")
    assert prefix == "/envs/venv"
    assert pkg_path == "/envs/venv/lib/python3.11/site-packages"


def test_find_package_virtualenv_windows_style():
    with (
        patch.object(sys, "prefix", "/sys_py"),
        patch(
            "flask.sansio.scaffold._find_package_path",
            return_value="/envs/venv/Lib/site-packages",
        ),
    ):
        prefix, pkg_path = find_package("mypkg")
    assert prefix == "/envs/venv"
    assert pkg_path == "/envs/venv/Lib/site-packages"


def test_find_package_direct_site_packages():
    with (
        patch.object(sys, "prefix", "/sys_py"),
        patch(
            "flask.sansio.scaffold._find_package_path",
            return_value="/custom/site-packages",
        ),
    ):
        prefix, pkg_path = find_package("mypkg")
    assert prefix == "/custom"
    assert pkg_path == "/custom/site-packages"


def test_find_package_not_installed():
    with (
        patch.object(sys, "prefix", "/sys_py"),
        patch(
            "flask.sansio.scaffold._find_package_path",
            return_value="/workspace/myproj",
        ),
    ):
        prefix, pkg_path = find_package("myproj")
    assert prefix is None
    assert pkg_path == "/workspace/myproj"
