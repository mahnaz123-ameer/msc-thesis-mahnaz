import pytest
from rich.protocol import rich_cast
from rich.text import Text


class ToStr:
    def __rich__(self):
        return "rendered"


class ToText:
    def __rich__(self):
        return Text("text")


class Chain:
    def __rich__(self):
        return ToStr()


class SelfReturning:
    def __rich__(self):
        return SelfReturning()


class Gibberish:
    def __getattr__(self, name):
        return lambda *a, **k: "anything"

    def __repr__(self):
        return "<Gibberish>"


def test_plain_string_unchanged():
    assert rich_cast("hello") == "hello"


def test_non_renderable_returned_unchanged():
    obj = object()
    assert rich_cast(obj) is obj


def test_none_unchanged():
    assert rich_cast(None) is None


def test_calls_rich_method():
    assert rich_cast(ToStr()) == "rendered"


def test_returns_text():
    result = rich_cast(ToText())
    assert isinstance(result, Text)
    assert result.plain == "text"


def test_recursive_cast():
    assert rich_cast(Chain()) == "rendered"


def test_class_not_called():
    assert rich_cast(ToStr) is ToStr


def test_infinite_loop_prevented():
    result = rich_cast(SelfReturning())
    assert isinstance(result, SelfReturning)


def test_gibberish_object_returns_repr():
    assert rich_cast(Gibberish()) == "<Gibberish>"


def test_text_unchanged():
    t = Text("x")
    assert rich_cast(t) is t


def test_rich_raising_propagates():
    class Bad:
        def __rich__(self):
            raise RuntimeError("bad")

    with pytest.raises(RuntimeError):
        rich_cast(Bad())
