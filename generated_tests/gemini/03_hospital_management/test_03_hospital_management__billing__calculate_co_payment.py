import pytest
from billing import calculate_co_payment


def test_normal_case_standard():
    # 20% co-payment on a 1000.00 bill
    assert calculate_co_payment(1000.00, 20) == 200.00


def test_normal_case_fractional_rounding():
    # 15% co-payment on a 333.33 bill -> 49.9995 rounds to 50.0
    assert calculate_co_payment(333.33, 15) == 50.0


def test_edge_case_zero_bill():
    assert calculate_co_payment(0.0, 20) == 0.0


def test_edge_case_zero_percent():
    assert calculate_co_payment(500.0, 0) == 0.0


def test_edge_case_max_percent():
    assert calculate_co_payment(500.0, 100) == 500.0


def test_invalid_negative_bill():
    assert calculate_co_payment(-100.0, 20) is None


def test_invalid_negative_percent():
    assert calculate_co_payment(500.0, -5) is None


def test_invalid_percent_greater_than_100():
    assert calculate_co_payment(500.0, 105) is None
