import pytest
from cards import calculate_late_payment_fee


def test_normal_case_exceeds_minimum():
    # 20000 * 2% = 400, which is > 300
    assert calculate_late_payment_fee(20000, 2, 300) == 400.0


def test_normal_case_hits_minimum():
    # 5000 * 2% = 100, which is < 300, so min_fee (300) is returned
    assert calculate_late_payment_fee(5000, 2, 300) == 300


def test_default_parameters_exceeds_minimum():
    # 20000 * 2% = 400 (using default fee_percent=2, min_fee=300)
    assert calculate_late_payment_fee(20000) == 400.0


def test_default_parameters_hits_minimum():
    # 1000 * 2% = 20 < 300, returns min_fee (300)
    assert calculate_late_payment_fee(1000) == 300


def test_custom_fee_percent_and_min_fee():
    # 10000 * 5% = 500, min_fee = 200 -> returns 500
    assert calculate_late_payment_fee(10000, fee_percent=5, min_fee=200) == 500.0


def test_custom_min_fee_applied():
    # 1000 * 5% = 50, min_fee = 200 -> returns 200
    assert calculate_late_payment_fee(1000, fee_percent=5, min_fee=200) == 200


def test_edge_case_zero_outstanding():
    assert calculate_late_payment_fee(0) == 0


def test_edge_case_negative_outstanding():
    assert calculate_late_payment_fee(-1500) == 0


def test_edge_case_float_outstanding():
    # 15000.50 * 2% = 300.01 -> > 300
    assert calculate_late_payment_fee(15000.50, 2, 300) == 300.01


def test_zero_fee_percent():
    # 10000 * 0% = 0, but min_fee is 300 -> returns 300
    assert calculate_late_payment_fee(10000, fee_percent=0, min_fee=300) == 300


def test_zero_min_fee():
    # 10000 * 2% = 200, min_fee = 0 -> returns 200
    assert calculate_late_payment_fee(10000, fee_percent=2, min_fee=0) == 200.0
