import pytest
from fare import calculate_cancellation_fee


def test_standard_policy():
    # Default policy is "standard", which incurs a fee of 20
    assert calculate_cancellation_fee(100) == 20
    assert calculate_cancellation_fee(50, cancel_policy="standard") == 20


def test_none_policy():
    # Policy "none" should always return 0 regardless of fare
    assert calculate_cancellation_fee(100, cancel_policy="none") == 0


def test_after_accept_policy():
    # Policy "after_accept" incurs a fee of 30
    assert calculate_cancellation_fee(100, cancel_policy="after_accept") == 30


def test_after_start_policy():
    # Policy "after_start" incurs a fee of 50
    assert calculate_cancellation_fee(100, cancel_policy="after_start") == 50


def test_invalid_policy():
    # Unknown/invalid policy should default to 0
    assert calculate_cancellation_fee(100, cancel_policy="invalid_policy") == 0
    assert calculate_cancellation_fee(100, cancel_policy="") == 0


def test_zero_fare():
    # Fare of 0 should return 0 regardless of the policy
    assert calculate_cancellation_fee(0) == 0
    assert calculate_cancellation_fee(0, cancel_policy="after_start") == 0


def test_negative_fare():
    # Negative fare should return 0 regardless of the policy
    assert calculate_cancellation_fee(-50) == 0
    assert calculate_cancellation_fee(-10, cancel_policy="after_start") == 0


def test_float_fare():
    # Floating point fares greater than 0 should work normally
    assert calculate_cancellation_fee(45.50, cancel_policy="standard") == 20
    assert calculate_cancellation_fee(0.01, cancel_policy="after_start") == 50
