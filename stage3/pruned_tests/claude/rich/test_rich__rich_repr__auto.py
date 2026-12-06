# The supplied snippet is only a type overload. These tests target the runtime
# behaviour of rich.repr.auto: a class decorator that builds __repr__.
import pytest

from rich.repr import auto


def test_decorator_returns_same_class():
    class Foo:
        pass

    assert auto(Foo) is Foo


def test_custom_rich_repr_with_positional_value():
    @auto
    class Foo:
        def __rich_repr__(self):
            yield "hello"

    assert repr(Foo()) == "Foo('hello')"


def test_custom_rich_repr_with_keyword_values():
    @auto
    class Foo:
        def __rich_repr__(self):
            yield "a", 1
            yield "b", "two"

    assert repr(Foo()) == "Foo(a=1, b='two')"


def test_one_item_tuple_is_positional():
    @auto
    class Foo:
        def __rich_repr__(self):
            yield (1,)

    assert repr(Foo()) == "Foo(1)"


def test_none_key_is_positional():
    @auto
    class Foo:
        def __rich_repr__(self):
            yield None, "value"

    assert repr(Foo()) == "Foo('value')"


def test_value_equal_to_default_is_omitted():
    @auto
    class Foo:
        def __rich_repr__(self):
            yield "a", 1, 1
            yield "b", 2, 0

    assert repr(Foo()) == "Foo(b=2)"


def test_empty_rich_repr():
    @auto
    class Foo:
        def __rich_repr__(self):
            yield from ()

    assert repr(Foo()) == "Foo()"


def test_generates_rich_repr_from_init_signature():
    @auto
    class Foo:
        def __init__(self, a, b=2, *, c=3):
            self.a = a
            self.b = b
            self.c = c

    assert repr(Foo(1)) == "Foo(1)"
    assert repr(Foo(1, b=5, c=6)) == "Foo(1, b=5, c=6)"


def test_positional_only_parameter():
    @auto
    class Foo:
        def __init__(self, a, /):
            self.a = a

    assert repr(Foo("x")) == "Foo('x')"


def test_decorator_with_empty_parentheses():
    @auto()
    class Foo:
        def __rich_repr__(self):
            yield "a", 1

    assert repr(Foo()) == "Foo(a=1)"


def test_explicit_none_class_returns_decorator():
    class Foo:
        def __rich_repr__(self):
            yield 1

    decorator = auto(None)
    assert callable(decorator)
    assert repr(decorator(Foo)) is not None
    assert repr(Foo()) == "Foo(1)"


def test_angular_representation():
    @auto(angular=True)
    class Foo:
        def __rich_repr__(self):
            yield 1
            yield "b", 2

    assert repr(Foo()) == "<Foo 1 b=2>"


def test_angular_false():
    @auto(angular=False)
    class Foo:
        def __rich_repr__(self):
            yield 1

    assert repr(Foo()) == "Foo(1)"


def test_subclass_uses_its_own_name():
    @auto
    class Foo:
        def __rich_repr__(self):
            yield 1

    class Bar(Foo):
        pass

    assert repr(Bar()) == "Bar(1)"


def test_missing_attribute_raises_on_repr():
    @auto
    class Foo:
        def __init__(self, missing):
            pass

    with pytest.raises(Exception, match="Failed to auto generate"):
        repr(Foo(1))


def test_non_iterable_rich_repr_raises_type_error():
    @auto
    class Foo:
        def __rich_repr__(self):
            return None

    with pytest.raises(TypeError):
        repr(Foo())


def test_empty_tuple_item_raises_value_error():
    @auto
    class Foo:
        def __rich_repr__(self):
            yield ()

    with pytest.raises(ValueError):
        repr(Foo())


def test_builtin_type_raises_type_error():
    with pytest.raises(TypeError):
        auto(int)


def test_non_class_object_without_attributes_raises_attribute_error():
    with pytest.raises(AttributeError):
        auto(5)


def test_angular_cannot_be_passed_positionally():
    class Foo:
        pass

    with pytest.raises(TypeError):
        auto(Foo, True)
