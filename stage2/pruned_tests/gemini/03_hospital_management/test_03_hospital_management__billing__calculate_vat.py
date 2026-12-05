import pytest
from billing import calculate_vat

def test_calculate_vat_default_percentage():
    # Normal case: default 15% VAT on 100
    assert calculate_vat(100) == 15.0

def test_calculate_vat_custom_percentage():
    # Normal case: custom 20% VAT on 250
    assert calculate_vat(250, 20) == 50.0

def test_calculate_vat_zero_amount():
    # Edge case: zero amount
    assert calculate_vat(0) == 0.0

def test_calculate_vat_zero_percent():
    # Edge case: zero percent VAT
    assert calculate_vat(150, 0) == 0.0

def test_calculate_vat_rounding():
    # Edge case: requires rounding to 2 decimal places
    # 103.50 * 0.15 = 15.525 -> rounds to 15.53
    assert calculate_vat(103.50, 15) == 15.53

def test_calculate_vat_negative_amount():
    # Invalid input: negative amount
    assert calculate_vat(-100) is None

def test_calculate_vat_negative_percentage():
    # Invalid input: negative VAT percentage
    assert calculate_vat(100, -5) is None

def test_calculate_vat_both_negative():
    # Invalid input: both amount and percentage negative
    assert calculate_vat(-50, -10) is None
