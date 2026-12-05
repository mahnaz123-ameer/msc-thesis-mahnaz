import pytest

from pydantic._internal._fields import is_valid_field_name


def test_simple_name_is_valid():
    assert is_valid_field_name("name") is True


def test_name_with_inner_underscore_is_valid():
    assert is_valid_field_name("first_name") is True


def test_name_with_trailing_underscore_is_valid():
    assert is_valid_field_name("class_") is True


def test_uppercase_name_is_valid():
    assert is_valid_field_name("ID") is True


def test_single_leading_underscore_is_invalid():
    assert is_valid_field_name("_private") is False


def test_double_leading_underscore_is_invalid():
    assert is_valid_field_name("__dunder__") is False


def test_single_underscore_is_invalid():
    assert is_valid_field_name("_") is False


def test_empty_string_is_valid():
    assert is_valid_field_name("") is True


def test_name_starting_with_digit_is_valid():
    # The function only checks the leading underscore.
    assert is_valid_field_name("1abc") is True


def test_leading_whitespace_then_underscore_is_valid():
    assert is_valid_field_name(" _x") is True


@pytest.mark.parametrize("value", [None, 123, 1.5, ["_a"]])
def test_non_string_raises_attribute_error(value):
    with pytest.raises(AttributeError):
        is_valid_field_name(value)
