import pytest
from black.numerics import format_scientific_notation


def test_format_scientific_notation_basic():
    assert format_scientific_notation("1.5e10") == "1.5e10"


def test_format_scientific_notation_plus_sign_stripped():
    assert format_scientific_notation("1.5e+10") == "1.5e10"


def test_format_scientific_notation_minus_sign_preserved():
    assert format_scientific_notation("1.5e-10") == "1.5e-10"


def test_format_scientific_notation_formats_mantissa_dot():
    assert format_scientific_notation(".5e+2") == "0.5e2"
    assert format_scientific_notation("5.e-2") == "5.0e-2"


def test_format_scientific_notation_integer_mantissa():
    assert format_scientific_notation("3e4") == "3e4"


def test_format_scientific_notation_missing_e_raises():
    with pytest.raises(ValueError):
        format_scientific_notation("12345")
