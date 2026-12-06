import pytest

from pydantic._internal._fields import is_valid_field_name










def test_single_leading_underscore_is_invalid():
    assert is_valid_field_name("_private") is False












@pytest.mark.parametrize("value", [None, 123, 1.5, ["_a"]])
def test_non_string_raises_attribute_error(value):
    with pytest.raises(AttributeError):
        is_valid_field_name(value)
