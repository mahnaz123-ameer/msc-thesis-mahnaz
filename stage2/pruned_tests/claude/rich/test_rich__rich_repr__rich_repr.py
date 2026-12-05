import pytest

from rich.repr import rich_repr


def test_bare_decorator_with_rich_repr():
    @rich_repr
    class Foo:
        def __init__(self, a, b=2):
            self.a = a
            self.b = b

        def __rich_repr__(self):
            yield self.a
            yield "b", self.b

    assert repr(Foo(1)) == "Foo(1, b=2)"


def test_returns_same_class():
    class Foo:
        def __rich_repr__(self):
            yield 1

    assert rich_repr(Foo) is Foo


def test_default_value_is_omitted():
    @rich_repr
    class Foo:
        def __init__(self, a, b=2):
            self.a = a
            self.b = b

        def __rich_repr__(self):
            yield self.a
            yield "b", self.b, 2

    assert repr(Foo(1)) == "Foo(1)"
    assert repr(Foo(1, b=3)) == "Foo(1, b=3)"


def test_string_values_are_repr_quoted():
    @rich_repr
    class Foo:
        def __rich_repr__(self):
            yield "name", "bob"

    assert repr(Foo()) == "Foo(name='bob')"


def test_no_fields():
    @rich_repr
    class Empty:
        def __rich_repr__(self):
            return iter(())

    assert repr(Empty()) == "Empty()"


def test_decorator_with_parentheses():
    @rich_repr()
    class Foo:
        def __rich_repr__(self):
            yield "x", 1

    assert repr(Foo()) == "Foo(x=1)"


def test_angular_repr():
    @rich_repr(angular=True)
    class Foo:
        def __rich_repr__(self):
            yield "x", 1

    assert repr(Foo()) == "<Foo x=1>"


def test_auto_generated_from_init_signature():
    @rich_repr
    class Point:
        def __init__(self, x, y=0):
            self.x = x
            self.y = y

    assert repr(Point(1)) == "Point(1)"
    assert repr(Point(1, y=5)) == "Point(1, y=5)"


def test_auto_generated_rich_repr_added():
    @rich_repr
    class Point:
        def __init__(self, x):
            self.x = x

    assert hasattr(Point, "__rich_repr__")


def test_auto_repr_missing_attribute_raises():
    @rich_repr
    class Broken:
        def __init__(self, value):
            pass

    with pytest.raises(Exception):
        repr(Broken(1))


def test_error_inside_rich_repr_propagates():
    @rich_repr
    class Foo:
        def __rich_repr__(self):
            raise ValueError("boom")
            yield

    with pytest.raises(ValueError):
        repr(Foo())
