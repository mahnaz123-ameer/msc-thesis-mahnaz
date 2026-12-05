import pytest
from payment import validate_payment_amount


def test_exact_match():
    """Test when expected and received amounts are identical."""
    assert validate_payment_amount(100.0, 100.0) is True


def test_within_default_tolerance():
    """Test when the difference is within the default tolerance of 0.01."""
    assert validate_payment_amount(100.00, 100.005) is True
    assert validate_payment_amount(100.00, 99.995) is True


def test_outside_default_tolerance():
    """Test when the difference exceeds the default tolerance of 0.01."""
    assert validate_payment_amount(100.0, 100.02) is False
    assert validate_payment_amount(100.0, 99.98) is False


def test_custom_tolerance():
    """Test with a custom tolerance value."""
    assert validate_payment_amount(50.0, 52.0, tolerance=2.5) is True
    assert validate_payment_amount(50.0, 53.0, tolerance=2.5) is False


def test_zero_tolerance():
    """Test with zero tolerance where exact match is required."""
    assert validate_payment_amount(10.0, 10.0, tolerance=0.0) is True
    assert validate_payment_amount(10.0, 10.001, tolerance=0.0) is False


def test_negative_amounts():
    """Test handling of negative amounts (e.g., refunds or adjustments)."""
    assert validate_payment_amount(-50.0, -50.0) is True
    assert validate_payment_amount(-50.0, -50.005) is True
    assert validate_payment_amount(-50.0, -50.02) is False


def test_zero_expected_and_received():
    """Test when both expected and received amounts are zero."""
    assert validate_payment_amount(0.0, 0.0) is True


def test_invalid_types_raise_error():
    """Test that passing non-numeric types raises a TypeError."""
    with pytest.raises(TypeError):
        validate_payment_amount("100.0", 100.0)

    with pytest.raises(TypeError):
        validate_payment_amount(100.0, None)

    with pytest.raises(TypeError):
        validate_payment_amount(100.0, 100.0, tolerance="0.01")
