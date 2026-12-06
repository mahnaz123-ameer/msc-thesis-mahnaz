import pytest
from fare import is_surge_active


def test_surge_active_above_default_threshold():
    """Test when surge multiplier is strictly greater than the default threshold."""
    assert is_surge_active(1.5) is True


def test_surge_active_at_default_threshold():
    """Test when surge multiplier is exactly equal to the default threshold."""
    assert is_surge_active(1.2) is True


def test_surge_inactive_below_default_threshold():
    """Test when surge multiplier is less than the default threshold."""
    assert is_surge_active(1.1) is False
    assert is_surge_active(1.0) is False
    assert is_surge_active(0.9) is False


def test_surge_active_custom_threshold():
    """Test with a custom threshold where surge is active."""
    assert is_surge_active(2.0, threshold=1.5) is True
    assert is_surge_active(1.5, threshold=1.5) is True


def test_surge_inactive_custom_threshold():
    """Test with a custom threshold where surge is inactive."""
    assert is_surge_active(1.4, threshold=1.5) is False


@pytest.mark.parametrize(
    "multiplier, threshold, expected",
    [
        (0.0, 1.0, False),
        (1.0, 0.5, True),
        (5.0, 5.0, True),
        (-1.0, -2.0, True),
        (-2.0, -1.0, False),
    ],
)
def test_surge_edge_cases_and_negative_values(multiplier, threshold, expected):
    """Test various edge cases including zero and negative multipliers/thresholds."""
    assert is_surge_active(multiplier, threshold) is expected
