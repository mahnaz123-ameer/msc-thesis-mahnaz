import pytest

from pydantic._internal._fields import is_valid_privateattr_name


def test_single_underscore_prefix_is_valid():
    assert is_valid_privateattr_name("_private") is True


def test_single_underscore_with_trailing_underscore_is_valid():
    assert is_valid_privateattr_name("_x_") is True


def test_lone_underscore_is_valid():
    assert is_valid_privateattr_name("_") is True


def test_double_underscore_prefix_is_invalid():
    assert is_valid_privateattr_name("__private") is False


def test_dunder_name_is_invalid():
    assert is_valid_privateattr_name("__init__") is False


def test_double_underscore_only_is_invalid():
    assert is_valid_privateattr_name("__") is False


def test_triple_underscore_is_invalid():
    assert is_valid_privateattr_name("___x") is False


def test_public_name_is_invalid():
    assert is_valid_privateattr_name("public") is False


def test_trailing_underscore_only_is_invalid():
    assert is_valid_privateattr_name("name_") is False


def test_empty_string_is_invalid():
    assert is_valid_privateattr_name("") is False


@pytest.mark.parametrize("value", [None, 0, b"_x"[0], object()])
def test_non_string_raises_attribute_error(value):
    with pytest.raises(AttributeError):
        is_valid_privateattr_name(value)
