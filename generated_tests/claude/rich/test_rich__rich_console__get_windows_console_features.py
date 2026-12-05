import pytest

import rich._windows as windows_module
import rich.console as console_module
from rich.console import get_windows_console_features


@pytest.fixture
def reset_cache(monkeypatch):
    monkeypatch.setattr(console_module, "_windows_console_features", None)


def test_returns_object_with_vt_and_truecolor(reset_cache):
    features = get_windows_console_features()
    assert isinstance(features.vt, bool)
    assert isinstance(features.truecolor, bool)


def test_result_is_cached(reset_cache):
    first = get_windows_console_features()
    second = get_windows_console_features()
    assert first is second


def test_returns_existing_cached_value(monkeypatch):
    sentinel = object()
    monkeypatch.setattr(console_module, "_windows_console_features", sentinel)
    assert get_windows_console_features() is sentinel


def test_uses_windows_module_when_not_cached(reset_cache, monkeypatch):
    sentinel = object()
    monkeypatch.setattr(windows_module, "get_windows_console_features", lambda: sentinel)
    assert get_windows_console_features() is sentinel
    assert console_module._windows_console_features is sentinel


def test_windows_module_called_only_once(reset_cache, monkeypatch):
    calls = []

    def fake():
        calls.append(1)
        return object()

    monkeypatch.setattr(windows_module, "get_windows_console_features", fake)
    get_windows_console_features()
    get_windows_console_features()
    assert len(calls) == 1


def test_arguments_raise_type_error():
    with pytest.raises(TypeError):
        get_windows_console_features(1)
