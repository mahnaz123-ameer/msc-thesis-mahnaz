import pytest
from black.numerics import format_float_or_int_string


def test_format_float_or_int_string_integer():
    assert format_float_or_int_string("42") == "42"








def test_format_float_or_int_string_only_dot():
    assert format_float_or_int_string(".") == "0.0"


def test_format_float_or_int_string_invalid_multiple_dots():
    with pytest.raises(ValueError):
        format_float_or_int_string("1.2.3")
