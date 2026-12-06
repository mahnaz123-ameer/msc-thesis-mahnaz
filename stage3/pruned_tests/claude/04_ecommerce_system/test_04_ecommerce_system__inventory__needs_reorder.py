import pytest
from inventory import needs_reorder


def test_needs_reorder_below_point():
    assert needs_reorder(5, 10) is True


def test_needs_reorder_at_point():
    assert needs_reorder(10, 10) is True








def test_negative_stock():
    assert needs_reorder(-1, 0) is True


def test_float_values():
    assert needs_reorder(9.99, 10) is True
    assert needs_reorder(10.01, 10) is False




def test_none_stock_raises():
    with pytest.raises(TypeError):
        needs_reorder(None, 10)


def test_string_reorder_point_raises():
    with pytest.raises(TypeError):
        needs_reorder(5, "10")
