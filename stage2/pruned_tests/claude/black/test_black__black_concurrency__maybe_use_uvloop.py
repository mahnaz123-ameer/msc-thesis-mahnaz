import asyncio
import sys

import pytest

from black.concurrency import maybe_use_uvloop


def test_returns_event_loop():
    loop = maybe_use_uvloop()
    try:
        assert isinstance(loop, asyncio.AbstractEventLoop)
    finally:
        loop.close()


def test_returned_loop_not_closed_and_not_running():
    loop = maybe_use_uvloop()
    try:
        assert not loop.is_closed()
        assert not loop.is_running()
    finally:
        loop.close()


def test_returned_loop_can_run_coroutine():
    loop = maybe_use_uvloop()

    async def coro():
        return 42

    try:
        assert loop.run_until_complete(coro()) == 42
    finally:
        loop.close()


def test_new_loop_each_call():
    l1 = maybe_use_uvloop()
    l2 = maybe_use_uvloop()
    try:
        assert l1 is not l2
    finally:
        l1.close()
        l2.close()


def test_fallback_when_uvloop_missing(monkeypatch):
    monkeypatch.setattr(sys, "platform", "linux")
    monkeypatch.setitem(sys.modules, "uvloop", None)
    loop = maybe_use_uvloop()
    try:
        assert isinstance(loop, asyncio.AbstractEventLoop)
        assert type(loop).__module__.startswith("asyncio")
    finally:
        loop.close()


def test_fallback_when_winloop_missing_on_windows(monkeypatch):
    monkeypatch.setattr(sys, "platform", "win32")
    monkeypatch.setitem(sys.modules, "winloop", None)
    loop = maybe_use_uvloop()
    try:
        assert isinstance(loop, asyncio.AbstractEventLoop)
    finally:
        loop.close()


def test_uses_uvloop_when_available(monkeypatch):
    import types

    sentinel = asyncio.new_event_loop()
    fake = types.ModuleType("uvloop")
    fake.new_event_loop = lambda: sentinel
    monkeypatch.setattr(sys, "platform", "linux")
    monkeypatch.setitem(sys.modules, "uvloop", fake)
    try:
        assert maybe_use_uvloop() is sentinel
    finally:
        sentinel.close()


def test_uses_winloop_on_windows(monkeypatch):
    import types

    sentinel = asyncio.new_event_loop()
    fake = types.ModuleType("winloop")
    fake.new_event_loop = lambda: sentinel
    monkeypatch.setattr(sys, "platform", "win32")
    monkeypatch.setitem(sys.modules, "winloop", fake)
    try:
        assert maybe_use_uvloop() is sentinel
    finally:
        sentinel.close()


def test_other_errors_propagate(monkeypatch):
    import types

    fake = types.ModuleType("uvloop")

    def boom():
        raise RuntimeError("fail")

    fake.new_event_loop = boom
    monkeypatch.setattr(sys, "platform", "linux")
    monkeypatch.setitem(sys.modules, "uvloop", fake)
    with pytest.raises(RuntimeError):
        maybe_use_uvloop()
