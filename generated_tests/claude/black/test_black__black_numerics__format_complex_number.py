import pytest

from black.numerics import format_complex_number


def test_integer_complex_unchanged():
    assert format_complex_number("10j") == "10j"


def test_uppercase_suffix_preserved():
    assert format_complex_number("10J") == "10J"


def test_float_complex_unchanged():
    assert format_complex_number("1.5j") == "1.5j"


def test_trailing_dot_gets_zero():
    assert format_complex_number("1.j") == "1.0j"


def test_leading_dot_gets_zero():
    assert format_complex_number(".5j") == "0.5j"


def test_zero():
    assert format_complex_number("0j") == "0j"


def test_single_digit():
    assert format_complex_number("3j") == "3j"


def test_underscored_number():
    assert format_complex_number("1_000j") == "1_000j"


def test_only_suffix():
    # number part is empty string
    result = format_complex_number("j")
    assert result.endswith("j")


def test_empty_string_raises_index_error():
    with pytest.raises(IndexError):
        format_complex_number("")


def test_non_string_raises():
    with pytest.raises(TypeError):
        format_complex_number(10)
