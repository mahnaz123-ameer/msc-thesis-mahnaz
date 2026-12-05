import contextlib

import pytest

import click._termui_impl as termui_impl
from click.termui import raw_terminal


@pytest.fixture
def fake_raw(monkeypatch):
    state = {"calls": 0, "entered": False, "exited": False}

    @contextlib.contextmanager
    def fake_raw_terminal():
        state["calls"] += 1
        state["entered"] = True
        try:
            yield 42
        finally:
            state["exited"] = True

    monkeypatch.setattr(termui_impl, "raw_terminal", fake_raw_terminal)
    return state


def test_delegates_to_impl(fake_raw):
    raw_terminal()
    assert fake_raw["calls"] == 1


def test_returns_context_manager(fake_raw):
    cm = raw_terminal()
    assert hasattr(cm, "__enter__")
    assert hasattr(cm, "__exit__")


def test_yields_file_descriptor_from_impl(fake_raw):
    with raw_terminal() as fd:
        assert fd == 42


def test_enter_and_exit_are_called(fake_raw):
    with raw_terminal():
        assert fake_raw["entered"] is True
        assert fake_raw["exited"] is False
    assert fake_raw["exited"] is True


def test_each_call_creates_new_context(fake_raw):
    with raw_terminal():
        pass
    with raw_terminal():
        pass
    assert fake_raw["calls"] == 2


def test_returns_exact_object_from_impl(monkeypatch):
    sentinel = object()
    monkeypatch.setattr(termui_impl, "raw_terminal", lambda: sentinel)
    assert raw_terminal() is sentinel


def test_exception_propagates_and_cleans_up(fake_raw):
    with pytest.raises(KeyError):
        with raw_terminal():
            raise KeyError("x")
    assert fake_raw["exited"] is True


def test_impl_error_propagates(monkeypatch):
    def broken():
        raise OSError("no terminal")

    monkeypatch.setattr(termui_impl, "raw_terminal", broken)
    with pytest.raises(OSError):
        raw_terminal()


def test_takes_no_arguments():
    with pytest.raises(TypeError):
        raw_terminal(1)
