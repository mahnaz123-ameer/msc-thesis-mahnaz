import pytest
from order import calculate_order_item_count


def test_sums_quantities():
    order = {"items": {"p1": {"quantity": 2}, "p2": {"quantity": 3}}}
    assert calculate_order_item_count(order) == 5


def test_missing_quantity_defaults_to_one():
    order = {"items": {"p1": {}, "p2": {"quantity": 4}}}
    assert calculate_order_item_count(order) == 5


def test_empty_items_returns_zero():
    assert calculate_order_item_count({"items": {}}) == 0


def test_none_order_returns_zero():
    assert calculate_order_item_count(None) == 0


def test_empty_order_returns_zero():
    assert calculate_order_item_count({}) == 0


def test_order_without_items_key_returns_zero():
    assert calculate_order_item_count({"status": "pending"}) == 0


def test_zero_quantity_items():
    order = {"items": {"p1": {"quantity": 0}, "p2": {"quantity": 0}}}
    assert calculate_order_item_count(order) == 0


def test_single_item():
    assert calculate_order_item_count({"items": {"p1": {"quantity": 7}}}) == 7


def test_items_not_dict_raises():
    with pytest.raises(AttributeError):
        calculate_order_item_count({"items": [{"quantity": 1}]})


def test_non_numeric_quantity_raises():
    with pytest.raises(TypeError):
        calculate_order_item_count({"items": {"p1": {"quantity": "2"}}})
