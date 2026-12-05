import pytest
from loans import calculate_prepayment_penalty


def test_calculate_prepayment_penalty_normal():
    # Standard calculation with default 2% penalty
    assert calculate_prepayment_penalty(10000) == 200.00
    assert calculate_prepayment_penalty(5000) == 100.00


def test_calculate_prepayment_penalty_custom_percent():
    # Custom penalty percentage
    assert calculate_prepayment_penalty(10000, penalty_percent=5) == 500.00
    assert calculate_prepayment_penalty(10000, penalty_percent=0) == 0.00
    assert calculate_prepayment_penalty(10000, penalty_percent=1.5) == 150.00


def test_calculate_prepayment_penalty_rounding():
    # Test cases that require rounding to 2 decimal places
    assert calculate_prepayment_penalty(1234.56, penalty_percent=3.5) == 43.21


def test_calculate_prepayment_penalty_edge_zero():
    # Zero outstanding balance should return None
    assert calculate_prepayment_penalty(0) is None


def test_calculate_prepayment_penalty_edge_negative():
    # Negative outstanding balance should return None
    assert calculate_prepayment_penalty(-500) is None
    assert calculate_prepayment_penalty(-0.01) is None
