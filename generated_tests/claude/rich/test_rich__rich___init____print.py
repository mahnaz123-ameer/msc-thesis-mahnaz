import io

import pytest

import rich
from rich import print
from rich.console import Console


def test_prints_single_object_to_file():
    buffer = io.StringIO()
    print("hello", file=buffer)
    assert buffer.getvalue() == "hello\n"


def test_multiple_objects_default_separator():
    buffer = io.StringIO()
    print("a", "b", "c", file=buffer)
    assert buffer.getvalue() == "a b c\n"


def test_custom_separator():
    buffer = io.StringIO()
    print("a", "b", sep="-", file=buffer)
    assert buffer.getvalue() == "a-b\n"


def test_custom_end():
    buffer = io.StringIO()
    print("x", end="!", file=buffer)
    assert buffer.getvalue() == "x!"


def test_empty_end():
    buffer = io.StringIO()
    print("x", end="", file=buffer)
    assert buffer.getvalue() == "x"


def test_no_objects_prints_newline():
    buffer = io.StringIO()
    print(file=buffer)
    assert buffer.getvalue() == "\n"


def test_markup_is_rendered_not_printed_literally():
    buffer = io.StringIO()
    print("[bold]hi[/bold]", file=buffer)
    assert buffer.getvalue() == "hi\n"


def test_non_string_objects():
    buffer = io.StringIO()
    print(1, 2.5, None, file=buffer)
    assert buffer.getvalue() == "1 2.5 None\n"


def test_flush_argument_has_no_effect():
    buffer = io.StringIO()
    print("x", file=buffer, flush=True)
    assert buffer.getvalue() == "x\n"


def test_returns_none():
    assert print("x", file=io.StringIO()) is None


def test_uses_global_console_when_no_file(monkeypatch):
    buffer = io.StringIO()
    monkeypatch.setattr(rich, "_console", Console(file=buffer))
    print("global")
    assert buffer.getvalue() == "global\n"


def test_writes_to_stdout_by_default(capsys, monkeypatch):
    monkeypatch.setattr(rich, "_console", None)
    print("to stdout")
    assert "to stdout" in capsys.readouterr().out


def test_invalid_file_object_raises():
    with pytest.raises(AttributeError):
        print("x", file=object())
