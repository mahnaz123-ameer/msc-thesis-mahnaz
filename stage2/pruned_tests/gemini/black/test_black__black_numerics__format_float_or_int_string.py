import pytest
from black.numerics import format_float_or_int_string


def test_format_float_or_int_string_integer():
    assert format_float_or_int_string("42") == "42"


def test_format_float_or_int_string_standard_float():
    assert format_float_or_int_string("1.23") == "1.23"


def test_format_float_or_int_string_leading_dot():
    assert format_float_or_int_string(".5") == "0.5"


def test_format_float_or_int_string_trailing_dot():
    assert format_float_or_int_string("5.") == "5.0"


def test_format_float_or_int_string_only_dot():
    assert format_float_or_int_string(".") == "0.0"


def test_format_float_or_int_string_invalid_multiple_dots():
    with pytest.raises(ValueError):
        format_float_or_int_string("1.2.3")
