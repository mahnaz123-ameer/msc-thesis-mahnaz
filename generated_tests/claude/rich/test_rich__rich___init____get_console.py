import pytest

import rich
from rich import get_console
from rich.console import Console


def test_returns_console_instance():
    assert isinstance(get_console(), Console)


def test_returns_same_instance_on_repeated_calls():
    assert get_console() is get_console()


def test_creates_new_console_when_global_is_none(monkeypatch):
    monkeypatch.setattr(rich, "_console", None)
    console = get_console()
    assert isinstance(console, Console)
    assert rich._console is console


def test_new_console_is_cached(monkeypatch):
    monkeypatch.setattr(rich, "_console", None)
    first = get_console()
    second = get_console()
    assert first is second


def test_returns_preexisting_global_console(monkeypatch):
    custom = Console(width=42)
    monkeypatch.setattr(rich, "_console", custom)
    assert get_console() is custom


def test_returned_console_can_print(monkeypatch):
    import io

    buffer = io.StringIO()
    monkeypatch.setattr(rich, "_console", Console(file=buffer))
    get_console().print("hello")
    assert buffer.getvalue() == "hello\n"


def test_arguments_raise_type_error():
    with pytest.raises(TypeError):
        get_console("unexpected")
