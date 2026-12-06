import pytest
from rich.protocol import is_renderable


class RichObj:
    def __rich__(self):
        return "rich"


class RichConsoleObj:
    def __rich_console__(self, console, options):
        yield "console"


class PlainObj:
    pass


def test_is_renderable_str():
    assert is_renderable("hello") is True
    assert is_renderable("") is True


def test_is_renderable_protocol_objects():
    assert is_renderable(RichObj()) is True
    assert is_renderable(RichConsoleObj()) is True


def test_is_renderable_non_renderable():
    assert is_renderable(PlainObj()) is False
    assert is_renderable(123) is False
    assert is_renderable(None) is False
    assert is_renderable([1, 2, 3]) is False
