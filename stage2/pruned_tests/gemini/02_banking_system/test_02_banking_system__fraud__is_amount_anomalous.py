import pytest
from fraud import is_amount_anomalous

def test_amount_normal():
    # Amount is within the normal range
    assert is_amount_anomalous(100, 50) is False

def test_amount_exactly_at_threshold():
    # Amount is exactly account_average * multiplier (not strictly greater)
    assert is_amount_anomalous(250, 50, multiplier=5) is False

def test_amount_anomalous():
    # Amount strictly exceeds the threshold
    assert is_amount_anomalous(251, 50, multiplier=5) is True

def test_custom_multiplier():
    # Test with a custom multiplier
    assert is_amount_anomalous(150, 50, multiplier=2) is True
    assert is_amount_anomalous(100, 50, multiplier=2) is False

def test_zero_account_average():
    # Edge case: account average is zero
    assert is_amount_anomalous(1000, 0) is False

def test_negative_account_average():
    # Edge case: account average is negative
    assert is_amount_anomalous(100, -50) is False

def test_zero_amount():
    # Edge case: transaction amount is zero
    assert is_amount_anomalous(0, 50) is False

def test_negative_amount():
    # Edge case: transaction amount is negative (refunds, etc.)
    assert is_amount_anomalous(-10, 50) is False

def test_zero_multiplier():
    # Edge case: multiplier is zero
    assert is_amount_anomalous(10, 50, multiplier=0) is True
    assert is_amount_anomalous(0, 50, multiplier=0) is False

def test_negative_multiplier():
    # Edge case: multiplier is negative
    assert is_amount_anomalous(10, 50, multiplier=-1) is True
    assert is_amount_anomalous(-100, 50, multiplier=-1) is False
