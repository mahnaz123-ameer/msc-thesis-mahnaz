import io

import pytest
from rich import inspect
from rich.console import Console


def make_console(width=100):
    buf = io.StringIO()
    return Console(file=buf, width=width, color_system=None, force_terminal=False), buf


class Sample:
    """A sample class for inspection.

    Second paragraph of docs.
    """

    public_attr = 1
    _private_attr = 2

    def method(self):
        """Do something."""
        return 42


def test_returns_none():
    console, _ = make_console()
    assert inspect(1, console=console) is None


def test_outputs_type_title_for_int():
    console, buf = make_console()
    inspect(42, console=console)
    out = buf.getvalue()
    assert "int" in out
    assert "42" in out


def test_custom_title():
    console, buf = make_console()
    inspect([1, 2, 3], console=console, title="My Custom Title")
    assert "My Custom Title" in buf.getvalue()


def test_shows_public_attribute():
    console, buf = make_console()
    inspect(Sample(), console=console)
    assert "public_attr" in buf.getvalue()


def test_private_hidden_by_default():
    console, buf = make_console()
    inspect(Sample(), console=console)
    assert "_private_attr" not in buf.getvalue()


def test_private_shown_when_enabled():
    console, buf = make_console()
    inspect(Sample(), console=console, private=True)
    assert "_private_attr" in buf.getvalue()


def test_methods_hidden_by_default():
    console, buf = make_console()
    inspect(Sample(), console=console)
    assert "def method" not in buf.getvalue()


def test_methods_shown_when_enabled():
    console, buf = make_console()
    inspect(Sample(), console=console, methods=True)
    out = buf.getvalue()
    assert "method" in out
    assert "Do something." in out


def test_docs_shown_by_default():
    console, buf = make_console()
    inspect(Sample(), console=console)
    assert "A sample class for inspection." in buf.getvalue()


def test_docs_disabled():
    console, buf = make_console()
    inspect(Sample(), console=console, docs=False)
    assert "A sample class for inspection." not in buf.getvalue()


def test_dunder_shown_when_enabled():
    console, buf = make_console()
    inspect(Sample(), console=console, dunder=True)
    assert "__class__" in buf.getvalue() or "__dict__" in buf.getvalue()


def test_all_shows_private_and_dunder():
    console, buf = make_console()
    inspect(Sample(), console=console, all=True)
    out = buf.getvalue()
    assert "_private_attr" in out
    assert "__" in out


def test_inspect_none():
    console, buf = make_console()
    inspect(None, console=console)
    assert "None" in buf.getvalue()


def test_inspect_function():
    def my_func(a, b=2):
        """Adds things."""
        return a + b

    console, buf = make_console()
    inspect(my_func, console=console)
    out = buf.getvalue()
    assert "my_func" in out


def test_inspect_inspect_itself():
    console, buf = make_console()
    inspect(inspect, console=console)
    out = buf.getvalue()
    assert "Inspect any Python object" in out


def test_value_false_hides_value():
    console, buf = make_console()
    inspect("unique_value_string_xyz", console=console, value=False)
    assert "unique_value_string_xyz" not in buf.getvalue()


def test_positional_option_raises():
    console, _ = make_console()
    with pytest.raises(TypeError):
        inspect(1, console, None)


def test_missing_obj_raises():
    with pytest.raises(TypeError):
        inspect()
