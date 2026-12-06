import io

import pytest

import rich
from rich.console import Console
from rich.pretty import pprint


def make_console(width=80):
    buffer = io.StringIO()
    return Console(file=buffer, width=width), buffer


def test_prints_dict():
    console, buffer = make_console()
    pprint({"a": 1}, console=console)
    assert buffer.getvalue() == "{'a': 1}\n"


def test_prints_list():
    console, buffer = make_console()
    pprint([1, 2, 3], console=console)
    assert buffer.getvalue() == "[1, 2, 3]\n"


def test_prints_string_repr():
    console, buffer = make_console()
    pprint("hi", console=console)
    assert buffer.getvalue() == "'hi'\n"


def test_prints_none():
    console, buffer = make_console()
    pprint(None, console=console)
    assert buffer.getvalue() == "None\n"


def test_max_length_abbreviates_container():
    console, buffer = make_console()
    pprint([1, 2, 3, 4], console=console, max_length=2)
    assert buffer.getvalue() == "[1, 2, ... +2]\n"


def test_max_string_truncates():
    console, buffer = make_console()
    pprint("abcdef", console=console, max_string=3)
    assert buffer.getvalue() == "'abc'+3\n"


def test_max_depth_limits_nesting():
    console, buffer = make_console()
    pprint({"a": {"b": 1}}, console=console, max_depth=1)
    assert buffer.getvalue() == "{'a': {...}}\n"


def test_expand_all_uses_multiple_lines():
    console, buffer = make_console()
    pprint([1, 2], console=console, expand_all=True)
    assert len(buffer.getvalue().splitlines()) == 4


def test_long_content_is_expanded_on_narrow_console():
    console, buffer = make_console(width=20)
    pprint({"key_one": 1, "key_two": 2, "key_three": 3}, console=console)
    assert len(buffer.getvalue().splitlines()) > 1


def test_uses_global_console_by_default(monkeypatch):
    console, buffer = make_console()
    monkeypatch.setattr(rich, "_console", console)
    pprint([1])
    assert buffer.getvalue() == "[1]\n"


def test_returns_none():
    console, _ = make_console()
    assert pprint(1, console=console) is None


def test_console_must_be_keyword():
    console, _ = make_console()
    with pytest.raises(TypeError):
        pprint([1], console)


def test_invalid_console_raises():
    with pytest.raises(AttributeError):
        pprint([1], console=object())
