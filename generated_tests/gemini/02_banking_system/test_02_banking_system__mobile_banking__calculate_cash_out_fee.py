import pytest
from mobile_banking import calculate_cash_out_fee


def test_calculate_cash_out_fee_normal():
    # 100 * 0.0185 = 1.85
    assert calculate_cash_out_fee(100) == 1.85


def test_calculate_cash_out_fee_rounding():
    # 150 * 0.0185 = 2.775 -> rounds to 2.78
    assert calculate_cash_out_fee(150) == 2.78
    # 50 * 0.0185 = 0.925 -> rounds to 0.93
    assert calculate_cash_out_fee(50) == 0.93


def test_calculate_cash_out_fee_large_amount():
    # 10000 * 0.0185 = 185.0
    assert calculate_cash_out_fee(10000) == 185.0


def test_calculate_cash_out_fee_edge_zero():
    assert calculate_cash_out_fee(0) is None


def test_calculate_cash_out_fee_invalid_negative():
    assert calculate_cash_out_fee(-100) is None
    assert calculate_cash_out_fee(-0.01) is None
