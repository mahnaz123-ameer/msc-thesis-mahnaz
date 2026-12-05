import pytest
from examination import calculate_retake_fee


def test_first_retake():
    """Test retake fee calculation for the first retake."""
    assert calculate_retake_fee(100, 1) == 100


def test_multiple_retakes():
    """Test retake fee calculation for subsequent retakes."""
    assert calculate_retake_fee(50, 2) == 100
    assert calculate_retake_fee(50, 3) == 150


def test_float_original_fee():
    """Test retake fee with floating-point original fee."""
    assert calculate_retake_fee(75.50, 2) == pytest.approx(151.0)


def test_zero_original_fee():
    """Test retake fee when the original fee is zero."""
    assert calculate_retake_fee(0, 1) == 0
    assert calculate_retake_fee(0, 5) == 0


def test_zero_retake_number():
    """Test retake fee when retake number is 0 (returns None)."""
    assert calculate_retake_fee(100, 0) is None


def test_negative_retake_number():
    """Test retake fee with negative retake numbers (returns None)."""
    assert calculate_retake_fee(100, -1) is None
    assert calculate_retake_fee(100, -10) is None


def test_large_numbers():
    """Test retake fee with large fee and retake values."""
    assert calculate_retake_fee(1000000, 50) == 50000000


def test_negative_original_fee():
    """Test calculation behavior with a negative original fee."""
    assert calculate_retake_fee(-50, 2) == -100


def test_invalid_retake_number_type():
    """Test that non-numeric retake_number raises a TypeError."""
    with pytest.raises(TypeError):
        calculate_retake_fee(100, "1")

    with pytest.raises(TypeError):
        calculate_retake_fee(100, None)


def test_invalid_original_fee_type():
    """Test that invalid original_fee raises a TypeError when multiplied."""
    with pytest.raises(TypeError):
        calculate_retake_fee(None, 2)
