import pytest
from pydantic.alias_generators import to_pascal


def test_to_pascal_normal():
    assert to_pascal("hello_world") == "HelloWorld"
    assert to_pascal("foo_bar_baz") == "FooBarBaz"




def test_to_pascal_already_pascal():
    # .title() turns 'HelloWorld' into 'HelloWorld' via title-casing
    assert to_pascal("HelloWorld") == "HelloWorld"


def test_to_pascal_with_numbers():
    assert to_pascal("item_1_name") == "Item1Name"
    assert to_pascal("test_2_foo_3_bar") == "Test2Foo3Bar"
    assert to_pascal("v1_test") == "V1Test"


def test_to_pascal_consecutive_underscores():
    # Consecutive underscores lead to empty intermediate parts in title()
    assert to_pascal("hello__world") == "Hello_World"
    assert to_pascal("foo___bar") == "Foo__Bar"




def test_to_pascal_empty_string():
    assert to_pascal("") == ""


def test_to_pascal_non_string_input():
    # While type hints expect str, checking robust failure or behavior with non-string inputs if applicable
    with pytest.raises(AttributeError):
        to_pascal(None)  # type: ignore
    with pytest.raises(AttributeError):
        to_pascal(123)  # type: ignore
