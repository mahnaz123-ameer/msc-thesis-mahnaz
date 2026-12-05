import os
import sys
import types
from unittest.mock import MagicMock, patch
import pytest
from flask.helpers import get_root_path


def test_get_root_path_already_imported_module():
    mod = types.ModuleType("fake_loaded_mod")
    mod.__file__ = "/opt/pkg/mod.py"
    with patch.dict(sys.modules, {"fake_loaded_mod": mod}):
        assert get_root_path("fake_loaded_mod") == os.path.abspath("/opt/pkg")


def test_get_root_path_via_loader_get_filename():
    loader = MagicMock()
    loader.get_filename.return_value = "/opt/other/__init__.py"
    spec = types.SimpleNamespace(loader=loader)
    with (
        patch.dict(sys.modules, {"unloaded_mod": None}),
        patch("importlib.util.find_spec", return_value=spec),
    ):
        # Ensure sys.modules.get returns None
        sys.modules.pop("unloaded_mod", None)
        assert get_root_path("unloaded_mod") == os.path.abspath("/opt/other")


def test_get_root_path_no_loader_falls_back_to_cwd():
    with (
        patch("importlib.util.find_spec", return_value=None),
        patch("os.getcwd", return_value="/current/workdir"),
    ):
        assert get_root_path("nonexistent_mod_xyz") == "/current/workdir"


def test_get_root_path_namespace_package_raises_runtime_error():
    loader = object()  # no get_filename
    spec = types.SimpleNamespace(loader=loader)
    ns_mod = types.ModuleType("ns_mod_xyz")

    def fake_import(name):
        sys.modules[name] = ns_mod
        return ns_mod

    with (
        patch("importlib.util.find_spec", return_value=spec),
        patch("builtins.__import__", side_effect=fake_import),
    ):
        sys.modules.pop("ns_mod_xyz", None)
        try:
            with pytest.raises(RuntimeError, match="No root path can be found"):
                get_root_path("ns_mod_xyz")
        finally:
            sys.modules.pop("ns_mod_xyz", None)
