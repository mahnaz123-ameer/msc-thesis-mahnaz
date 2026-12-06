import pytest
from inventory import calculate_reorder_quantity

def test_stock_above_reorder_point():
    """Current stock is well above the reorder point."""
    assert calculate_reorder_quantity(150, 100, 200) == 0

def test_stock_equal_to_reorder_point():
    """Current stock is exactly at the reorder point."""
    assert calculate_reorder_quantity(100, 100, 200) == 0



def test_negative_current_stock():
    """Current stock is negative (e.g., backorders exist)."""
    assert calculate_reorder_quantity(-20, 50, 100) == 120

def test_current_stock_greater_than_max_stock():
    """Edge case where current stock somehow exceeds max stock while below reorder point."""
    assert calculate_reorder_quantity(120, 150, 100) == 0


def test_invalid_types_raise_error():
    """Invalid input types should raise a TypeError."""
    with pytest.raises(TypeError):
        calculate_reorder_quantity("50", 100, 200)
    with pytest.raises(TypeError):
        calculate_reorder_quantity(50, "100", 200)
    with pytest.raises(TypeError):
        calculate_reorder_quantity(50, 100, "200")
