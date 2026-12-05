import pytest
from staff import calculate_leave_balance

def test_normal_case():
    # Standard calculation where total leave is greater than used leave
    assert calculate_leave_balance(20, 5) == 15

def test_exact_leave_used():
    # Total leave equals used leave
    assert calculate_leave_balance(10, 10) == 0

def test_zero_used_leave():
    # No leave used yet
    assert calculate_leave_balance(15, 0) == 15

def test_over_used_leave():
    # Used leave exceeds total leave, should return 0 instead of negative
    assert calculate_leave_balance(10, 15) == 0

def test_zero_total_and_used():
    # Both inputs are zero
    assert calculate_leave_balance(0, 0) == 0

def test_negative_total_leave():
    # Invalid input: negative total leave days
    assert calculate_leave_balance(-5, 2) is None

def test_negative_used_leave():
    # Invalid input: negative used leave days
    assert calculate_leave_balance(10, -3) is None

def test_both_negative_leave():
    # Invalid input: both parameters are negative
    assert calculate_leave_balance(-10, -5) is None
