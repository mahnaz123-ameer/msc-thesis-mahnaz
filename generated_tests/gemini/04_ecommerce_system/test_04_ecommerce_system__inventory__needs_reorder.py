import pytest
from inventory import needs_reorder


def test_needs_reorder_below_point():
    """Test when current stock is strictly less than the reorder point."""
    assert needs_reorder(5, 10) is True


def test_needs_reorder_at_point():
    """Test when current stock is exactly equal to the reorder point."""
    assert needs_reorder(10, 10) is True


def test_does_not_need_reorder_above_point():
    """Test when current stock is strictly greater than the reorder point."""
    assert needs_reorder(15, 10) is False


def test_edge_case_zero_stock_and_zero_point():
    """Test edge case where both stock and reorder point are zero."""
    assert needs_reorder(0, 0) is True


def test_edge_case_zero_stock_positive_point():
    """Test edge case where stock is zero and reorder point is positive."""
    assert needs_reorder(0, 5) is True


def test_edge_case_negative_stock():
    """Test edge case where stock is negative (e.g., oversold)."""
    assert needs_reorder(-2, 5) is True


def test_invalid_input_types():
    """Test that non-numeric inputs raise a TypeError."""
    with pytest.raises(TypeError):
        needs_reorder("10", 5)

    with pytest.raises(TypeError):
        needs_reorder(10, "5")

    with pytest.raises(TypeError):
        needs_reorder(None, 5)
