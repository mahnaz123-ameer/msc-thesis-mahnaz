import asyncio
import sys
import types
import pytest
from black.concurrency import maybe_use_uvloop


def test_maybe_use_uvloop_fallback_asyncio(monkeypatch):
    monkeypatch.setitem(sys.modules, "uvloop", None)
    monkeypatch.setitem(sys.modules, "winloop", None)
    loop = maybe_use_uvloop()
    try:
        assert isinstance(loop, asyncio.AbstractEventLoop)
    finally:
        loop.close()


def test_maybe_use_uvloop_non_win32_uses_uvloop(monkeypatch):
    sentinel = object()
    fake_uvloop = types.SimpleNamespace(new_event_loop=lambda: sentinel)
    monkeypatch.setattr(sys, "platform", "linux")
    monkeypatch.setitem(sys.modules, "uvloop", fake_uvloop)
    assert maybe_use_uvloop() is sentinel


def test_maybe_use_uvloop_win32_uses_winloop(monkeypatch):
    sentinel = object()
    fake_winloop = types.SimpleNamespace(new_event_loop=lambda: sentinel)
    monkeypatch.setattr(sys, "platform", "win32")
    monkeypatch.setitem(sys.modules, "winloop", fake_winloop)
    assert maybe_use_uvloop() is sentinel
