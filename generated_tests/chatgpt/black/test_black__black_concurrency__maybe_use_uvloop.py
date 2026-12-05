from black.concurrency import maybe_use_uvloop
import asyncio
import builtins
import sys
import types


def test_default_returns_event_loop():
    loop = maybe_use_uvloop()
    assert isinstance(loop, asyncio.AbstractEventLoop)
    loop.close()


def test_default_loop_is_not_running():
    loop = maybe_use_uvloop()
    assert not loop.is_running()
    loop.close()


def test_each_call_returns_a_fresh_loop():
    first, second = maybe_use_uvloop(), maybe_use_uvloop()
    assert first is not second
    first.close(); second.close()


def test_uses_uvloop_provider_when_available(monkeypatch):
    import black.concurrency as module
    marker = object()
    provider = types.SimpleNamespace(new_event_loop=lambda: marker)
    monkeypatch.setattr(module.sys, "platform", "darwin")
    monkeypatch.setitem(sys.modules, "uvloop", provider)
    assert maybe_use_uvloop() is marker


def test_uses_winloop_provider_on_windows(monkeypatch):
    import black.concurrency as module
    marker = object()
    provider = types.SimpleNamespace(new_event_loop=lambda: marker)
    monkeypatch.setattr(module.sys, "platform", "win32")
    monkeypatch.setitem(sys.modules, "winloop", provider)
    assert maybe_use_uvloop() is marker


def test_falls_back_when_uvloop_import_fails(monkeypatch):
    real_import = builtins.__import__
    def blocked(name, *args, **kwargs):
        if name == "uvloop": raise ImportError("unavailable")
        return real_import(name, *args, **kwargs)
    monkeypatch.setattr(builtins, "__import__", blocked)
    loop = maybe_use_uvloop()
    assert isinstance(loop, asyncio.AbstractEventLoop)
    loop.close()


def test_falls_back_when_winloop_import_fails(monkeypatch):
    import black.concurrency as module
    real_import = builtins.__import__
    def blocked(name, *args, **kwargs):
        if name == "winloop": raise ImportError("unavailable")
        return real_import(name, *args, **kwargs)
    monkeypatch.setattr(module.sys, "platform", "win32")
    monkeypatch.setattr(builtins, "__import__", blocked)
    loop = maybe_use_uvloop()
    assert isinstance(loop, asyncio.AbstractEventLoop)
    loop.close()


def test_fallback_loop_can_be_closed():
    loop = maybe_use_uvloop()
    loop.close()
    assert loop.is_closed()


def test_fallback_loop_can_run_a_callback():
    loop = asyncio.new_event_loop()
    try:
        assert loop.run_until_complete(asyncio.sleep(0)) is None
    finally: loop.close()


def test_uvloop_function_is_callable():
    assert callable(maybe_use_uvloop)
