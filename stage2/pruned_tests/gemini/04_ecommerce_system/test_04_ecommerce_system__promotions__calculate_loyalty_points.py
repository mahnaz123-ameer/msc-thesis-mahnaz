import pytest
from promotions import calculate_loyalty_points

def test_zero_order_total():
    """Test that zero order total returns zero points."""
    assert calculate_loyalty_points(0) == 0

def test_negative_order_total():
    """Test that negative order total returns zero points."""
    assert calculate_loyalty_points(-50) == 0

def test_order_total_below_100():
    """Test that order totals below 100 return zero points."""
    assert calculate_loyalty_points(99.99) == 0

def test_order_total_exact_100():
    """Test that an order total of exactly 100 returns the base points."""
    assert calculate_loyalty_points(100) == 1

def test_order_total_multiple_of_100():
    """Test order totals that are clean multiples of 100."""
    assert calculate_loyalty_points(500) == 5

def test_order_total_with_fraction():
    """Test that order totals truncate correctly below the next 100 threshold."""
    assert calculate_loyalty_points(250.75) == 2

def test_custom_points_per_100():
    """Test calculation with a custom points_per_100 multiplier."""
    assert calculate_loyalty_points(300, points_per_100=3) == 9

def test_zero_points_per_100():
    """Test that a multiplier of zero yields zero points regardless of total."""
    assert calculate_loyalty_points(500, points_per_100=0) == 0

def test_negative_points_per_100():
    """Test with a negative points_per_100 multiplier."""
    assert calculate_loyalty_points(200, points_per_100=-2) == -4
