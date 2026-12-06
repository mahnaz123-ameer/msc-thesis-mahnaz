import pytest
from fees import get_outstanding_fee






def test_edge_case_zero_total_fee():
    """Test when total fee is zero."""
    assert get_outstanding_fee(0.0, 0.0) == 0.0


def test_edge_case_overpayment():
    """Test when amount paid exceeds total fee (should not return negative)."""
    assert get_outstanding_fee(500.0, 600.0) == 0.0


def test_floating_point_rounding():
    """Test rounding behavior for floating-point arithmetic."""
    # 0.1 + 0.2 floating point precision issue in Python
    assert get_outstanding_fee(100.333, 50.111) == 50.22


def test_invalid_input_negative_total_fee():
    """Test that negative total_fee returns None."""
    assert get_outstanding_fee(-100.0, 50.0) is None


def test_invalid_input_negative_amount_paid():
    """Test that negative amount_paid returns None."""
    assert get_outstanding_fee(100.0, -50.0) is None


def test_invalid_input_both_negative():
    """Test that both negative inputs return None."""
    assert get_outstanding_fee(-100.0, -50.0) is None
