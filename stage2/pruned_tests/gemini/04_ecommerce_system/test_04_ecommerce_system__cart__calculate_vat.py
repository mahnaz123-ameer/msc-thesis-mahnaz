import pytest
from cart import calculate_vat


def test_calculate_vat_default_percent():
    # Test standard subtotal with default 5% VAT
    assert calculate_vat(100) == 5.0
    assert calculate_vat(200) == 10.0


def test_calculate_vat_custom_percent():
    # Test standard subtotal with custom VAT percentages
    assert calculate_vat(100, vat_percent=10) == 10.0
    assert calculate_vat(200, vat_percent=20) == 40.0
    assert calculate_vat(150, vat_percent=0) == 0.0


def test_calculate_vat_rounding():
    # Test cases where rounding to 2 decimal places is necessary
    assert calculate_vat(33.33, vat_percent=5) == 1.67
    assert calculate_vat(10, vat_percent=33) == 3.3


def test_calculate_vat_zero_subtotal():
    # Test subtotal of zero
    assert calculate_vat(0) == 0.0
    assert calculate_vat(0, vat_percent=20) == 0.0


def test_calculate_vat_negative_subtotal():
    # Edge case: negative subtotal should return None according to function logic
    assert calculate_vat(-1) is None
    assert calculate_vat(-100.50, vat_percent=15) is None


def test_calculate_vat_float_subtotal():
    # Test with floating point subtotals
    assert calculate_vat(45.50, vat_percent=10) == 4.55
