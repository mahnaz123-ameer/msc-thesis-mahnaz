import io

import pytest

import rich
import rich.jupyter as jupyter_module
from rich.console import Console
from rich.jupyter import print


class FakeConsole:
    def __init__(self):
        self.calls = []

    def print(self, *args, **kwargs):
        self.calls.append((args, kwargs))
        return "result"


@pytest.fixture
def fake_console(monkeypatch):
    console = FakeConsole()
    monkeypatch.setattr(jupyter_module, "get_console", lambda: console)
    return console


def test_forwards_positional_arguments(fake_console):
    print("a", "b", 1)
    assert fake_console.calls == [(("a", "b", 1), {})]


def test_forwards_keyword_arguments(fake_console):
    print("x", sep="-", end="!", style="bold")
    assert fake_console.calls == [(("x",), {"sep": "-", "end": "!", "style": "bold"})]


def test_no_arguments(fake_console):
    print()
    assert fake_console.calls == [((), {})]


def test_returns_console_print_result(fake_console):
    assert print("x") == "result"


def test_writes_through_real_console(monkeypatch):
    buffer = io.StringIO()
    monkeypatch.setattr(rich, "_console", Console(file=buffer))
    print("hello", "world")
    assert buffer.getvalue() == "hello world\n"


def test_markup_rendered_with_real_console(monkeypatch):
    buffer = io.StringIO()
    monkeypatch.setattr(rich, "_console", Console(file=buffer))
    print("[red]warn[/red]")
    assert buffer.getvalue() == "warn\n"


def test_invalid_keyword_raises_type_error(monkeypatch):
    monkeypatch.setattr(rich, "_console", Console(file=io.StringIO()))
    with pytest.raises(TypeError):
        print("x", not_a_real_kwarg=True)
