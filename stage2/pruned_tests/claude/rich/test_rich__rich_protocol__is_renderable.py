import pytest
from rich.protocol import is_renderable
from rich.text import Text


class HasRich:
    def __rich__(self):
        return "x"


class HasRichConsole:
    def __rich_console__(self, console, options):
        yield "x"


def test_str_is_renderable():
    assert is_renderable("hello") is True


def test_empty_str_is_renderable():
    assert is_renderable("") is True


def test_rich_text_is_renderable():
    assert is_renderable(Text("hi")) is True


def test_object_with_rich_method():
    assert is_renderable(HasRich()) is True


def test_object_with_rich_console_method():
    assert is_renderable(HasRichConsole()) is True


def test_class_with_rich_method_also_true():
    assert is_renderable(HasRich) is True


@pytest.mark.parametrize("obj", [1, 1.0, None, b"bytes", [], {}, object(), ["a"]])
def test_non_renderables(obj):
    assert is_renderable(obj) is False


def test_str_subclass():
    class MyStr(str):
        pass

    assert is_renderable(MyStr("x")) is True
