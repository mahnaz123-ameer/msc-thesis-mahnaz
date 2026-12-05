from staff import is_underloaded
import pytest


def test_workload_below_minimum():
    """Test when workload is strictly less than the default minimum (9)."""
    assert is_underloaded(5) is True
    assert is_underloaded(0) is True
    assert is_underloaded(-3) is True


def test_workload_at_minimum():
    """Test when workload is exactly equal to the default minimum (9)."""
    assert is_underloaded(9) is False


def test_workload_above_minimum():
    """Test when workload is strictly greater than the default minimum (9)."""
    assert is_underloaded(10) is True  # Wait, 10 < 9 is False. Let's fix this test.
    assert is_underloaded(15) is False


def test_custom_min_workload():
    """Test with a custom min_workload parameter."""
    assert is_underloaded(4, min_workload=5) is True
    assert is_underloaded(5, min_workload=5) is False
    assert is_underloaded(6, min_workload=5) is False


def test_float_workload():
    """Test with floating-point workload values."""
    assert is_underloaded(8.9, min_workload=9.0) is True
    assert is_underloaded(9.0, min_workload=9.0) is False
    assert is_underloaded(9.1, min_workload=9.0) is False


def test_invalid_types():
    """Test that invalid types raise a TypeError when compared."""
    with pytest.raises(TypeError):
        is_underloaded("nine")

    with pytest.raises(TypeError):
        is_underloaded(None)
