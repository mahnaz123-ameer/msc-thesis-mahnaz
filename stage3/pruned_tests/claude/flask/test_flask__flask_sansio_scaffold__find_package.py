import os
import sys

import pytest
from flask.sansio.scaffold import find_package


@pytest.fixture
def isolated(tmp_path, monkeypatch):
    monkeypatch.setattr(sys, "path", [str(tmp_path)] + list(sys.path))
    monkeypatch.chdir(tmp_path)
    return tmp_path


def test_returns_tuple():
    result = find_package("flask")
    assert isinstance(result, tuple)
    assert len(result) == 2


def test_installed_package_has_prefix():
    prefix, path = find_package("flask")
    assert prefix is not None
    assert os.path.isdir(os.path.join(path, "flask"))


def test_submodule_uses_root_package():
    assert find_package("flask.cli") == find_package("flask")


def test_unknown_module_returns_cwd(isolated):
    prefix, path = find_package("totally_missing_module_abc123")
    assert prefix is None
    assert path == os.getcwd()


def test_local_module_not_installed(isolated):
    (isolated / "my_local_mod_xyz.py").write_text("x = 1\n")
    prefix, path = find_package("my_local_mod_xyz")
    assert prefix is None
    assert os.path.realpath(path) == os.path.realpath(str(isolated))


def test_local_package_not_installed(isolated):
    pkg = isolated / "my_local_pkg_xyz"
    pkg.mkdir()
    (pkg / "__init__.py").write_text("")
    prefix, path = find_package("my_local_pkg_xyz")
    assert prefix is None
    assert os.path.realpath(path) == os.path.realpath(str(isolated))


def test_unix_virtualenv_layout(tmp_path, monkeypatch):
    site = tmp_path / "venv" / "lib" / "python3.99" / "site-packages"
    site.mkdir(parents=True)
    (site / "venvmod_xyz.py").write_text("")
    monkeypatch.setattr(sys, "path", [str(site)] + list(sys.path))
    monkeypatch.setattr(sys, "prefix", str(tmp_path / "elsewhere"))
    prefix, path = find_package("venvmod_xyz")
    assert os.path.realpath(path) == os.path.realpath(str(site))
    assert os.path.realpath(prefix) == os.path.realpath(str(tmp_path / "venv"))


def test_windows_virtualenv_layout(tmp_path, monkeypatch):
    site = tmp_path / "venv" / "Lib" / "site-packages"
    site.mkdir(parents=True)
    (site / "winmod_xyz.py").write_text("")
    monkeypatch.setattr(sys, "path", [str(site)] + list(sys.path))
    monkeypatch.setattr(sys, "prefix", str(tmp_path / "elsewhere"))
    prefix, path = find_package("winmod_xyz")
    assert os.path.realpath(prefix) == os.path.realpath(str(tmp_path / "venv"))


def test_other_site_packages_layout(tmp_path, monkeypatch):
    site = tmp_path / "custom" / "site-packages"
    site.mkdir(parents=True)
    (site / "othermod_xyz.py").write_text("")
    monkeypatch.setattr(sys, "path", [str(site)] + list(sys.path))
    monkeypatch.setattr(sys, "prefix", str(tmp_path / "elsewhere"))
    prefix, path = find_package("othermod_xyz")
    assert os.path.realpath(prefix) == os.path.realpath(str(tmp_path / "custom"))


def test_installed_under_sys_prefix(tmp_path, monkeypatch):
    lib = tmp_path / "prefix" / "stuff"
    lib.mkdir(parents=True)
    (lib / "prefmod_xyz.py").write_text("")
    monkeypatch.setattr(sys, "path", [str(lib)] + list(sys.path))
    monkeypatch.setattr(sys, "prefix", str(tmp_path / "prefix"))
    prefix, path = find_package("prefmod_xyz")
    assert prefix == os.path.abspath(str(tmp_path / "prefix"))


def test_none_raises():
    with pytest.raises((TypeError, AttributeError)):
        find_package(None)
