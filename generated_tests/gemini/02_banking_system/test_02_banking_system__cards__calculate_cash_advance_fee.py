import pytest
from cards import calculate_cash_advance_fee

def test_normal_case_exceeds_minimum():
    # 10,000 * 3% = 300, which is greater than min_fee (250)
    result = calculate_cash_advance_fee(10000)
    assert result == 300.0

def test_normal_case_below_minimum():
    # 5,000 * 3% = 150, which is less than min_fee (250), so min_fee applies
    result = calculate_cash_advance_fee(5000)
    assert result == 250

def test_exact_minimum_threshold():
    # 8,333.333... * 3% = 250
    # Let's test an amount where 3% equals exactly 250: 250 / 0.03 = 8333.333333333334
    amount = 250 / 0.03
    result = calculate_cash_advance_fee(amount)
    assert result == 250.0

def test_custom_fee_percent_and_min_fee():
    # amount = 1000, fee_percent = 5, min_fee = 30
    # 1000 * 5% = 50, greater than min_fee (30)
    result = calculate_cash_advance_fee(1000, fee_percent=5, min_fee=30)
    assert result == 50.0

def test_custom_fee_percent_hits_min_fee():
    # amount = 500, fee_percent = 2, min_fee = 30
    # 500 * 2% = 10, less than min_fee (30), so min_fee applies
    result = calculate_cash_advance_fee(500, fee_percent=2, min_fee=30)
    assert result == 30

def test_zero_amount():
    # Edge case: zero amount should return None according to function logic
    result = calculate_cash_advance_fee(0)
    assert result is None

def test_negative_amount():
    # Invalid input: negative amount should return None
    result = calculate_cash_advance_fee(-100)
    assert result is None

def test_float_amount_normal():
    # Test with float amounts
    result = calculate_cash_advance_fee(1234.56, fee_percent=3, min_fee=10)
    assert result == pytest.approx(1234.56 * 0.03)
