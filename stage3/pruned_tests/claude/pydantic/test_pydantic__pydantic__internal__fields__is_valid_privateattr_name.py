import pytest

from pydantic._internal._fields import is_valid_privateattr_name


def test_single_underscore_prefix_is_valid():
    assert is_valid_privateattr_name("_private") is True






def test_double_underscore_prefix_is_invalid():
    assert is_valid_privateattr_name("__private") is False














@pytest.mark.parametrize("value", [None, 0, b"_x"[0], object()])
def test_non_string_raises_attribute_error(value):
    with pytest.raises(AttributeError):
        is_valid_privateattr_name(value)
