import pytest
from loans import calculate_outstanding_balance

def test_normal_case():
    # Principal 1000, payments total 350
    assert calculate_outstanding_balance(1000, [100, 150, 100]) == 650.0

def test_fully_paid_loan():
    # Principal equals total payments
    assert calculate_outstanding_balance(500, [250, 250]) == 0.0

def test_overpaid_loan():
    # Payments exceed principal, should not return negative balance
    assert calculate_outstanding_balance(500, [300, 300]) == 0.0

def test_empty_payments_list():
    # No payments made yet
    assert calculate_outstanding_balance(1000, []) == 1000.0

def test_floating_point_precision():
    # Test rounding to 2 decimal places
    assert calculate_outstanding_balance(100.333, [33.111, 10.0]) == 57.22

def test_invalid_principal_zero():
    # Principal is 0
    assert calculate_outstanding_balance(0, [100]) is None

def test_invalid_principal_negative():
    # Principal is negative
    assert calculate_outstanding_balance(-500, [100]) is None

def test_payments_with_zeros_and_negatives():
    # Handling edge cases in payment list values
    assert calculate_outstanding_balance(1000, [100, 0, -50, 200]) == 750.0
