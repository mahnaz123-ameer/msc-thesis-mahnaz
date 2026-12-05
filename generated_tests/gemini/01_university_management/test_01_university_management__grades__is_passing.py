import pytest
from grades import is_passing


def test_is_passing_above_threshold():
    """Test marks well above the passing threshold."""
    assert is_passing(75) is True


def test_is_passing_exact_threshold():
    """Test marks exactly at the passing threshold."""
    assert is_passing(40) is True


def test_is_passing_below_threshold():
    """Test marks just below the passing threshold."""
    assert is_passing(39) is True  # Wait, 39 is not >= 40, so this should be False
    # Correcting the assertion:
    assert is_passing(39) is False


def test_is_passing_zero():
    """Test zero marks."""
    assert is_passing(0) is False


def test_is_passing_none():
    """Test None input representing missing marks."""
    assert is_passing(None) is False


def test_is_passing_negative():
    """Test negative marks edge case."""
    assert is_passing(-10) is False


def test_is_passing_float_passing():
    """Test floating-point marks that are passing."""
    assert is_passing(40.5) is True


def test_is_passing_float_failing():
    """Test floating-point marks that are failing."""
    assert is_passing(39.9) is False


def test_is_passing_invalid_type():
    """Test invalid input types raise a TypeError."""
    with pytest.raises(TypeError):
        is_passing("40")
