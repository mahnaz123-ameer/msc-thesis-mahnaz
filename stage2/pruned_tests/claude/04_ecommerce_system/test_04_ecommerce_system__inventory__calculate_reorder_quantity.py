import pytest
from inventory import calculate_reorder_quantity


def test_reorder_below_reorder_point():
    assert calculate_reorder_quantity(5, 10, 100) == 95


def test_reorder_zero_stock():
    assert calculate_reorder_quantity(0, 10, 50) == 50


def test_no_reorder_at_reorder_point():
    assert calculate_reorder_quantity(10, 10, 100) == 0


def test_no_reorder_above_reorder_point():
    assert calculate_reorder_quantity(15, 10, 100) == 0


def test_reorder_max_stock_below_current_clamped_to_zero():
    assert calculate_reorder_quantity(5, 10, 3) == 0


def test_reorder_max_stock_equal_to_current():
    assert calculate_reorder_quantity(5, 10, 5) == 0


def test_reorder_negative_stock():
    assert calculate_reorder_quantity(-5, 10, 100) == 105


def test_reorder_zero_reorder_point_never_reorders_non_negative_stock():
    assert calculate_reorder_quantity(0, 0, 100) == 0


def test_reorder_float_values():
    assert calculate_reorder_quantity(2.5, 5, 10) == 7.5


def test_reorder_none_stock_raises():
    with pytest.raises(TypeError):
        calculate_reorder_quantity(None, 10, 100)


def test_reorder_string_reorder_point_raises():
    with pytest.raises(TypeError):
        calculate_reorder_quantity(5, "10", 100)


def test_reorder_string_max_stock_raises():
    with pytest.raises(TypeError):
        calculate_reorder_quantity(5, 10, "100")
