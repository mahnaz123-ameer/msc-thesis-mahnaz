import pytest

import rich.pretty
import rich.traceback
from rich._extension import load_ipython_extension


@pytest.fixture
def calls(monkeypatch):
    recorded = []
    monkeypatch.setattr(rich.pretty, "install", lambda *a, **k: recorded.append("pretty"))
    monkeypatch.setattr(rich.traceback, "install", lambda *a, **k: recorded.append("traceback"))
    return recorded


def test_installs_pretty_and_traceback(calls):
    load_ipython_extension(object())
    assert calls == ["pretty", "traceback"]


def test_each_install_called_once(calls):
    load_ipython_extension(None)
    assert calls.count("pretty") == 1
    assert calls.count("traceback") == 1


def test_ip_argument_is_ignored(calls):
    load_ipython_extension("anything")
    assert calls == ["pretty", "traceback"]


def test_returns_none(calls):
    assert load_ipython_extension(None) is None


def test_repeated_calls(calls):
    load_ipython_extension(None)
    load_ipython_extension(None)
    assert calls == ["pretty", "traceback", "pretty", "traceback"]


def test_error_in_install_propagates(monkeypatch):
    def boom(*args, **kwargs):
        raise RuntimeError("fail")

    monkeypatch.setattr(rich.pretty, "install", boom)
    monkeypatch.setattr(rich.traceback, "install", lambda *a, **k: None)
    with pytest.raises(RuntimeError):
        load_ipython_extension(None)


def test_missing_argument_raises_type_error(calls):
    with pytest.raises(TypeError):
        load_ipython_extension()
