import sys
import types
from unittest.mock import patch
import pytest
from flask.cli import locate_app


def test_locate_app_best_app():
    mod = types.ModuleType("fake_app_mod")
    sentinel = object()
    with (
        patch.dict(sys.modules, {"fake_app_mod": mod}),
        patch("flask.cli.find_best_app", return_value=sentinel) as mock_best,
    ):
        res = locate_app("fake_app_mod", None)
        assert res is sentinel
        mock_best.assert_called_once_with(mod)


def test_locate_app_by_string():
    mod = types.ModuleType("fake_app_mod2")
    sentinel = object()
    with (
        patch.dict(sys.modules, {"fake_app_mod2": mod}),
        patch("flask.cli.find_app_by_string", return_value=sentinel) as mock_by_str,
    ):
        res = locate_app("fake_app_mod2", "create_app")
        assert res is sentinel
        mock_by_str.assert_called_once_with(mod, "create_app")


def test_locate_app_not_found_returns_none():
    res = locate_app("nonexistent_module_xyz_12345", None, raise_if_not_found=False)
    assert res is None


def test_locate_app_not_found_raises():
    with pytest.raises(Exception) as exc_info:
        locate_app("nonexistent_module_xyz_12345", None, raise_if_not_found=True)
    assert type(exc_info.value).__name__ == "NoAppException"
    assert "Could not import" in str(exc_info.value)


def test_locate_app_nested_import_error_raises():
    def _failing_import(name, *args, **kwargs):
        def _inner():
            raise ImportError("missing dep")
        _inner()

    with patch("builtins.__import__", side_effect=_failing_import):
        with pytest.raises(Exception) as exc_info:
            locate_app("broken_mod", None, raise_if_not_found=False)
    assert type(exc_info.value).__name__ == "NoAppException"
    assert "While importing" in str(exc_info.value)
