from types import SimpleNamespace

import pytest

import rich.console as console_module
from rich.console import detect_legacy_windows


def test_returns_bool():
    assert isinstance(detect_legacy_windows(), bool)


def test_not_windows_returns_false(monkeypatch):
    monkeypatch.setattr(console_module, "WINDOWS", False)
    assert detect_legacy_windows() is False


def test_not_windows_does_not_query_features(monkeypatch):
    def fail():
        raise AssertionError("should not be called")

    monkeypatch.setattr(console_module, "WINDOWS", False)
    monkeypatch.setattr(console_module, "get_windows_console_features", fail)
    assert detect_legacy_windows() is False


def test_windows_without_vt_is_legacy(monkeypatch):
    monkeypatch.setattr(console_module, "WINDOWS", True)
    monkeypatch.setattr(
        console_module, "get_windows_console_features", lambda: SimpleNamespace(vt=False)
    )
    assert detect_legacy_windows() is True


def test_windows_with_vt_is_not_legacy(monkeypatch):
    monkeypatch.setattr(console_module, "WINDOWS", True)
    monkeypatch.setattr(
        console_module, "get_windows_console_features", lambda: SimpleNamespace(vt=True)
    )
    assert detect_legacy_windows() is False


def test_features_without_vt_attribute_raise(monkeypatch):
    monkeypatch.setattr(console_module, "WINDOWS", True)
    monkeypatch.setattr(console_module, "get_windows_console_features", lambda: object())
    with pytest.raises(AttributeError):
        detect_legacy_windows()


def test_arguments_raise_type_error():
    with pytest.raises(TypeError):
        detect_legacy_windows(True)
