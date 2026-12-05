from httpx._transports.asgi import is_running_trio
import builtins
import types


def _with_async_library(monkeypatch, library):
    real_import = builtins.__import__
    fake = types.SimpleNamespace(current_async_library=lambda: library)
    def custom_import(name, *args, **kwargs):
        if name == "sniffio": return fake
        return real_import(name, *args, **kwargs)
    monkeypatch.setattr(builtins, "__import__", custom_import)


def test_missing_sniffio_returns_false():
    assert is_running_trio() is False


def test_detects_trio(monkeypatch):
    _with_async_library(monkeypatch, "trio")
    assert is_running_trio() is True


def test_asyncio_is_not_trio(monkeypatch):
    _with_async_library(monkeypatch, "asyncio")
    assert is_running_trio() is False


def test_curio_is_not_trio(monkeypatch):
    _with_async_library(monkeypatch, "curio")
    assert is_running_trio() is False


def test_case_sensitive_library_name(monkeypatch):
    _with_async_library(monkeypatch, "Trio")
    assert is_running_trio() is False


def test_empty_library_name(monkeypatch):
    _with_async_library(monkeypatch, "")
    assert is_running_trio() is False


def test_none_library_name(monkeypatch):
    _with_async_library(monkeypatch, None)
    assert is_running_trio() is False


def test_import_error_falls_back_to_false(monkeypatch):
    real_import = builtins.__import__
    def blocked(name, *args, **kwargs):
        if name == "sniffio": raise ImportError("not installed")
        return real_import(name, *args, **kwargs)
    monkeypatch.setattr(builtins, "__import__", blocked)
    assert is_running_trio() is False


def test_returns_boolean_for_trio(monkeypatch):
    _with_async_library(monkeypatch, "trio")
    assert type(is_running_trio()) is bool


def test_returns_boolean_for_fallback():
    assert type(is_running_trio()) is bool
