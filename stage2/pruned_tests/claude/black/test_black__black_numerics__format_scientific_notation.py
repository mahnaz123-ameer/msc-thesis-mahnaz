import pytest

from black.numerics import format_scientific_notation


def test_simple():
    assert format_scientific_notation("1e5") == "1e5"


def test_negative_exponent_kept():
    assert format_scientific_notation("1e-5") == "1e-5"


def test_positive_sign_removed():
    assert format_scientific_notation("1e+5") == "1e5"


def test_trailing_dot_mantissa():
    assert format_scientific_notation("1.e5") == "1.0e5"


def test_leading_dot_mantissa():
    assert format_scientific_notation(".5e10") == "0.5e10"


def test_float_mantissa_unchanged():
    assert format_scientific_notation("1.5e10") == "1.5e10"


def test_dot_and_negative_exponent():
    assert format_scientific_notation("2.e-3") == "2.0e-3"


def test_dot_and_positive_exponent():
    assert format_scientific_notation(".1e+3") == "0.1e3"


def test_zero_exponent():
    assert format_scientific_notation("1e0") == "1e0"


def test_underscores_in_mantissa():
    assert format_scientific_notation("1_000.e1_0") == "1_000.0e1_0"


def test_only_sign_after_e():
    assert format_scientific_notation("1e-") == "1e-"


def test_uppercase_e_not_supported():
    with pytest.raises(ValueError):
        format_scientific_notation("1E5")


def test_no_e_raises():
    with pytest.raises(ValueError):
        format_scientific_notation("12345")


def test_multiple_e_raises():
    with pytest.raises(ValueError):
        format_scientific_notation("1e5e3")


def test_non_string_raises():
    with pytest.raises((TypeError, AttributeError)):
        format_scientific_notation(1e5)
