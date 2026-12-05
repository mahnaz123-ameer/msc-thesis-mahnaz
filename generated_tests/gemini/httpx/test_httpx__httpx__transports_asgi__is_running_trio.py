import sys
import types
import pytest
from httpx._transports.asgi import is_running_trio


def test_is_running_trio_when_sniffio_missing(monkeypatch):
    monkeypatch.setitem(sys.modules, "sniffio", None)
    assert is_running_trio() is False


def test_is_running_trio_true(monkeypatch):
    fake_sniffio = types.SimpleNamespace(current_async_library=lambda: "trio")
    monkeypatch.setitem(sys.modules, "sniffio", fake_sniffio)
    assert is_running_trio() is True


def test_is_running_trio_asyncio(monkeypatch):
    fake_sniffio = types.SimpleNamespace(current_async_library=lambda: "asyncio")
    monkeypatch.setitem(sys.modules, "sniffio", fake_sniffio)
    assert is_running_trio() is False
