from driver import calculate_driver_incentive
import pytest


def test_incentive_below_target():
    """Test when total rides are less than the target, resulting in no bonus."""
    assert calculate_driver_incentive(5, 10, 100.0) == 0


def test_incentive_equal_to_target():
    """Test when total rides exactly meet the target, resulting in the bonus."""
    assert calculate_driver_incentive(10, 10, 100.0) == 100.0


def test_incentive_above_target():
    """Test when total rides exceed the target, resulting in the bonus."""
    assert calculate_driver_incentive(15, 10, 100.0) == 100.0






def test_incentive_negative_rides_raises_or_returns_zero():
    """Test behavior with negative total rides (should be less than target)."""
    assert calculate_driver_incentive(-5, 10, 100.0) == 0




def test_incentive_negative_bonus():
    """Test when the bonus amount is negative."""
    assert calculate_driver_incentive(12, 10, -50.0) == -50.0
