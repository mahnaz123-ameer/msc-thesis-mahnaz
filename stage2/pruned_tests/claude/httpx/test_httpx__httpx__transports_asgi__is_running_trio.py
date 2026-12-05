import asyncio
import sys
import types

import pytest
from httpx._transports.asgi import is_running_trio


def _fake_sniffio(monkeypatch, result=None, exc=None):
    mod = types.ModuleType("sniffio")

    def current_async_library():
        if exc is not None:
            raise exc
        return result

    mod.current_async_library = current_async_library
    monkeypatch.setitem(sys.modules, "sniffio", mod)


def test_returns_true_when_trio(monkeypatch):
    _fake_sniffio(monkeypatch, result="trio")
    assert is_running_trio() is True


def test_returns_false_when_asyncio(monkeypatch):
    _fake_sniffio(monkeypatch, result="asyncio")
    assert is_running_trio() is False


def test_returns_false_for_curio(monkeypatch):
    _fake_sniffio(monkeypatch, result="curio")
    assert is_running_trio() is False


def test_case_sensitive(monkeypatch):
    _fake_sniffio(monkeypatch, result="Trio")
    assert is_running_trio() is False


def test_returns_false_for_none(monkeypatch):
    _fake_sniffio(monkeypatch, result=None)
    assert is_running_trio() is False


def test_returns_false_when_sniffio_missing(monkeypatch):
    monkeypatch.setitem(sys.modules, "sniffio", None)
    assert is_running_trio() is False


def test_import_error_from_library_call_returns_false(monkeypatch):
    _fake_sniffio(monkeypatch, exc=ImportError("boom"))
    assert is_running_trio() is False


def test_other_exceptions_propagate(monkeypatch):
    _fake_sniffio(monkeypatch, exc=RuntimeError("no async library"))
    with pytest.raises(RuntimeError):
        is_running_trio()


def test_inside_asyncio_event_loop_is_false():
    async def main():
        return is_running_trio()

    assert asyncio.run(main()) is False


def test_returns_bool(monkeypatch):
    _fake_sniffio(monkeypatch, result="trio")
    assert isinstance(is_running_trio(), bool)


def test_takes_no_arguments():
    with pytest.raises(TypeError):
        is_running_trio(1)
