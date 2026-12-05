import pytest
from fees import calculate_total_payable


def test_normal_case_only_tuition():
    """Test when only tuition is provided and other parameters take default values."""
    assert calculate_total_payable(5000) == 5000


def test_normal_case_all_parameters():
    """Test when all parameters are positive numbers."""
    assert calculate_total_payable(5000, fine=100, hostel=1200, meal=800, other=50) == 7150


def test_normal_case_positional_and_keyword():
    """Test with a mix of positional and keyword arguments."""
    assert calculate_total_payable(1000, 50, hostel=200) == 1250


def test_edge_case_all_zero():
    """Test when all values are zero."""
    assert calculate_total_payable(0, fine=0, hostel=0, meal=0, other=0) == 0


def test_invalid_input_negative_tuition():
    """Test that a negative tuition fee returns None."""
    assert calculate_total_payable(-100, fine=50) is None


def test_invalid_input_negative_fine():
    """Test that a negative fine returns None."""
    assert calculate_total_payable(5000, fine=-10) is None


def test_invalid_input_negative_hostel():
    """Test that a negative hostel fee returns None."""
    assert calculate_total_payable(5000, hostel=-100) is None


def test_invalid_input_negative_meal():
    """Test that a negative meal fee returns None."""
    assert calculate_total_payable(5000, meal=-50) is None


def test_invalid_input_negative_other():
    """Test that a negative 'other' fee returns None."""
    assert calculate_total_payable(5000, other=-1) is None
