import pytest

from black.numerics import format_float_or_int_string


@pytest.mark.parametrize("text", ["0", "1", "123", "1_000", "", "abc"])
def test_no_dot_returned_unchanged(text):
    assert format_float_or_int_string(text) == text


def test_normal_float():
    assert format_float_or_int_string("1.5") == "1.5"


def test_trailing_dot_gets_zero():
    assert format_float_or_int_string("1.") == "1.0"


def test_leading_dot_gets_zero():
    assert format_float_or_int_string(".5") == "0.5"


def test_only_dot():
    assert format_float_or_int_string(".") == "0.0"


def test_already_normalized():
    assert format_float_or_int_string("0.0") == "0.0"


def test_underscores_preserved():
    assert format_float_or_int_string("1_000.000_1") == "1_000.000_1"


def test_large_number_trailing_dot():
    assert format_float_or_int_string("123456789.") == "123456789.0"


def test_long_fraction_leading_dot():
    assert format_float_or_int_string(".000001") == "0.000001"


def test_multiple_dots_raises():
    with pytest.raises(ValueError):
        format_float_or_int_string("1.2.3")


def test_non_string_raises():
    with pytest.raises(TypeError):
        format_float_or_int_string(1.5)


def test_returns_str():
    assert isinstance(format_float_or_int_string("1."), str)
