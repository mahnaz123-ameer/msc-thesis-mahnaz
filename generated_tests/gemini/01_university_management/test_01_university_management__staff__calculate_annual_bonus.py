import pytest
from staff import calculate_annual_bonus


def test_normal_case_default_bonus_months():
    """Test bonus calculation with standard positive salary and default bonus months."""
    assert calculate_annual_bonus(3000) == 3000


def test_normal_case_custom_bonus_months():
    """Test bonus calculation with custom positive salary and positive bonus months."""
    assert calculate_annual_bonus(2500, 3) == 7500


def test_decimal_values():
    """Test bonus calculation with float values for salary and months."""
    assert calculate_annual_bonus(1500.50, 2.0) == 3001.00


def test_edge_case_zero_salary():
    """Test that zero salary returns None."""
    assert calculate_annual_bonus(0, 2) is None


def test_edge_case_zero_bonus_months():
    """Test that zero bonus months returns None."""
    assert calculate_annual_bonus(5000, 0) is None


def test_edge_case_both_zero():
    """Test that both zero salary and zero months return None."""
    assert calculate_annual_bonus(0, 0) is None


def test_invalid_input_negative_salary():
    """Test that a negative basic salary returns None."""
    assert calculate_annual_bonus(-1000, 1) is None


def test_invalid_input_negative_bonus_months():
    """Test that negative bonus months return None."""
    assert calculate_annual_bonus(3000, -2) is None


def test_invalid_input_both_negative():
    """Test that both negative salary and negative months return None."""
    assert calculate_annual_bonus(-2000, -3) is None
