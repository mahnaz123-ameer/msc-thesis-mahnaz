import io
import pytest
from rich import inspect


class DummyConsole:
    def __init__(self):
        self.printed = []

    def print(self, obj):
        self.printed.append(obj)


class SampleObj:
    """Sample docstring."""
    x = 10
    _priv = 20
    __dunder_like = 30

    def method(self):
        return self.x


def test_inspect_basic_with_dummy_console():
    console = DummyConsole()
    obj = SampleObj()
    result = inspect(obj, console=console)
    assert result is None
    assert len(console.printed) == 1


def test_inspect_with_options():
    console = DummyConsole()
    obj = SampleObj()
    inspect(
        obj,
        console=console,
        title="Custom Title",
        help=False,
        methods=True,
        docs=False,
        private=True,
        dunder=True,
        sort=False,
        all=False,
        value=False,
    )
    assert len(console.printed) == 1
    rendered_inspect = console.printed[0]
    assert rendered_inspect.title == "Custom Title"
    assert rendered_inspect.help is False
    assert rendered_inspect.methods is True
    assert rendered_inspect.docs is False
    assert rendered_inspect.private is True
    assert rendered_inspect.dunder is True
    assert rendered_inspect.sort is False


def test_inspect_all_flag():
    console = DummyConsole()
    inspect(SampleObj(), console=console, all=True)
    assert len(console.printed) == 1
    rendered_inspect = console.printed[0]
    assert rendered_inspect.methods is True
    assert rendered_inspect.private is True
    assert rendered_inspect.dunder is True


def test_inspect_self_special_case():
    console = DummyConsole()
    inspect(inspect, console=console, help=False, methods=False)
    assert len(console.printed) == 1
    rendered_inspect = console.printed[0]
    assert rendered_inspect.help is True
    assert rendered_inspect.methods is True


def test_inspect_builtin_types():
    console = DummyConsole()
    for val in (42, "hello", [1, 2, 3], {"a": 1}, None):
        inspect(val, console=console)
    assert len(console.printed) == 5


def test_inspect_invalid_console():
    with pytest.raises(AttributeError):
        inspect(123, console=object())
