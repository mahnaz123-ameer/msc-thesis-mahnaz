import pytest
from black.numerics import format_complex_number


def test_format_complex_number_normal():
    # Test typical complex number strings ending in 'j' or 'J'
    assert format_complex_number("10j") == "10j"
    assert format_complex_number("3.14j") == "3.14j"
    assert format_complex_number("0j") == "0j"
    assert format_complex_number("1.0e10j") == "1.0e+10j"  # depends on format_float_or_int_string behavior


def test_format_complex_number_uppercase_suffix():
    # Test with capital 'J'
    assert format_complex_number("5J") == "5J"
    assert format_complex_number("2.5J") == "2.5J"


def test_format_complex_number_edges():
    # Test edge cases where the number part might need specific formatting
    assert format_complex_number(".5j") == "0.5j"
    assert format_complex_number("1.j") == "1.0j"
    assert format_complex_number("1e3j") == "1000.0j"


def test_format_complex_number_invalid_inputs():
    # Test that invalid strings (empty or missing suffix) raise appropriate errors
    with pytest.raises((IndexError, ValueError, TypeError)):
        format_complex_number("")

    # If the input doesn't end with j/J, format_float_or_int_string might fail or behave unexpectedly
    # depending on its implementation, but passing an empty string definitively triggers an IndexError via text[-1].
