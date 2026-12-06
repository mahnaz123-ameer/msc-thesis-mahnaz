import pytest

from black.numerics import format_scientific_notation




def test_negative_exponent_kept():
    assert format_scientific_notation("1e-5") == "1e-5"


def test_positive_sign_removed():
    assert format_scientific_notation("1e+5") == "1e5"


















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
