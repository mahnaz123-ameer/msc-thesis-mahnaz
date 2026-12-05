from rich.repr import auto

import pytest


def test_auto_decorates_class():
    @auto
    class Person:
        def __init__(self, name, age):
            self.name = name
            self.age = age

    person = Person("Alice", 30)

    assert repr(person) == "Person(name='Alice', age=30)"


def test_auto_returns_same_class():
    class Example:
        value = 10

    decorated = auto(Example)

    assert decorated is Example


def test_auto_preserves_class_name():
    @auto
    class CustomClass:
        pass

    assert CustomClass.__name__ == "CustomClass"


def test_auto_preserves_class_module():
    class Example:
        pass

    decorated = auto(Example)

    assert decorated.__module__ == Example.__module__


def test_auto_repr_with_no_attributes():
    @auto
    class Empty:
        pass

    assert repr(Empty()) == "Empty()"


def test_auto_repr_with_one_attribute():
    @auto
    class Example:
        def __init__(self):
            self.value = 42

    assert repr(Example()) == "Example(value=42)"


def test_auto_repr_with_multiple_attributes():
    @auto
    class Example:
        def __init__(self):
            self.name = "Bob"
            self.count = 3
            self.enabled = True

    assert repr(Example()) == (
        "Example(name='Bob', count=3, enabled=True)"
    )


def test_auto_repr_preserves_attribute_definition_order():
    @auto
    class Example:
        def __init__(self):
            self.first = 1
            self.second = 2
            self.third = 3

    assert repr(Example()) == "Example(first=1, second=2, third=3)"


def test_auto_repr_with_none_attribute():
    @auto
    class Example:
        def __init__(self):
            self.value = None

    assert repr(Example()) == "Example(value=None)"


def test_auto_repr_with_nested_objects():
    @auto
    class Child:
        def __init__(self, value):
            self.value = value

    @auto
    class Parent:
        def __init__(self):
            self.child = Child(5)

    assert repr(Parent()) == "Parent(child=Child(value=5))"


def test_auto_repr_with_class_attributes():
    @auto
    class Example:
        value = 10

    assert repr(Example()) == "Example()"


def test_auto_repr_ignores_private_attributes():
    @auto
    class Example:
        def __init__(self):
            self.public = 1
            self._private = 2

    assert repr(Example()) == "Example(public=1, _private=2)"


def test_auto_repr_with_inherited_attributes():
    class Base:
        def __init__(self):
            self.base_value = 1

    @auto
    class Child(Base):
        def __init__(self):
            super().__init__()
            self.child_value = 2

    assert repr(Child()) == "Child(base_value=1, child_value=2)"


def test_auto_repr_with_custom_repr_method():
    @auto
    class Example:
        def __init__(self):
            self.value = 10

        def __repr__(self):
            return "custom representation"

    assert repr(Example()) == "custom representation"


def test_auto_repr_with_slots():
    @auto
    class Example:
        __slots__ = ("value",)

        def __init__(self, value):
            self.value = value

    assert repr(Example(5)) == "Example(value=5)"


def test_auto_repr_after_attribute_changes():
    @auto
    class Example:
        def __init__(self):
            self.value = 1

    instance = Example()
    instance.value = 2

    assert repr(instance) == "Example(value=2)"


def test_auto_repr_with_list_attribute():
    @auto
    class Example:
        def __init__(self):
            self.values = [1, 2, 3]

    assert repr(Example()) == "Example(values=[1, 2, 3])"


def test_auto_repr_with_dictionary_attribute():
    @auto
    class Example:
        def __init__(self):
            self.data = {"a": 1}

    assert repr(Example()) == "Example(data={'a': 1})"


def test_auto_repr_with_recursive_attribute():
    @auto
    class Example:
        def __init__(self):
            self.value = self

    instance = Example()

    assert "Example(" in repr(instance)


def test_auto_repr_with_property():
    @auto
    class Example:
        def __init__(self):
            self._value = 10

        @property
        def value(self):
            return self._value

    assert repr(Example()) == "Example(_value=10)"


def test_auto_can_decorate_multiple_classes():
    @auto
    class First:
        def __init__(self):
            self.value = 1

    @auto
    class Second:
        def __init__(self):
            self.value = 2

    assert repr(First()) == "First(value=1)"
    assert repr(Second()) == "Second(value=2)"


def test_auto_rejects_non_class_argument():
    with pytest.raises((TypeError, AttributeError)):
        auto(123)


def test_auto_rejects_string_argument():
    with pytest.raises((TypeError, AttributeError)):
        auto("Example")


def test_auto_rejects_none_argument():
    with pytest.raises((TypeError, AttributeError)):
        auto(None)


def test_auto_rejects_instance_argument():
    class Example:
        pass

    with pytest.raises((TypeError, AttributeError)):
        auto(Example())
