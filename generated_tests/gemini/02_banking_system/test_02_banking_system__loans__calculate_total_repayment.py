from loans import calculate_total_repayment
import pytest


def test_calculate_total_repayment_normal():
    # Standard calculation
    assert calculate_total_repayment(1000.50, 12) == 12006.00
    assert calculate_total_repayment(500, 24) == 12000.00


def test_calculate_total_repayment_decimal_precision():
    # Test proper rounding
    assert calculate_total_repayment(333.333, 3) == 1000.0
    assert calculate_total_repayment(100.1, 3) == 300.3


def test_calculate_total_repayment_edge_cases():
    # Minimum positive values
    assert calculate_total_repayment(0.01, 1) == 0.01

    # Zero values
    assert calculate_total_repayment(0, 12) is None
    assert calculate_total_repayment(1000, 0) is None
    assert calculate_total_repayment(0, 0) is None


def test_calculate_total_repayment_invalid_inputs():
    # Negative values
    assert calculate_total_repayment(-500, 12) is None
    assert calculate_total_repayment(500, -12) is None
    assert calculate_total_repayment(-500, -12) is None
