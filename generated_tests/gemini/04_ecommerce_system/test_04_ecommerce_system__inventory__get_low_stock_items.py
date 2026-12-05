from unittest.mock import patch
import pytest

from inventory import get_low_stock_items


def test_normal_default_threshold():
    inventory = {"p1": {}, "p2": {}, "p3": {}, "p4": {}}
    stock_map = {"p1": 3, "p2": 10, "p3": 11, "p4": 25}

    with patch("inventory.get_total_stock", side_effect=lambda inv, pid: stock_map[pid]):
        result = get_low_stock_items(inventory)

    assert result == {"p1": 3, "p2": 10}


def test_normal_custom_threshold():
    inventory = {"a": {}, "b": {}, "c": {}}
    stock_map = {"a": 2, "b": 5, "c": 8}

    with patch("inventory.get_total_stock", side_effect=lambda inv, pid: stock_map[pid]):
        result = get_low_stock_items(inventory, threshold=5)

    assert result == {"a": 2, "b": 5}


def test_boundary_equal_to_threshold():
    inventory = {"below": {}, "equal": {}, "above": {}}
    stock_map = {"below": 9, "equal": 10, "above": 11}

    with patch("inventory.get_total_stock", side_effect=lambda inv, pid: stock_map[pid]):
        result = get_low_stock_items(inventory, threshold=10)

    assert result == {"below": 9, "equal": 10}


def test_all_items_low_stock():
    inventory = {"p1": {}, "p2": {}}
    stock_map = {"p1": 0, "p2": 4}

    with patch("inventory.get_total_stock", side_effect=lambda inv, pid: stock_map[pid]):
        result = get_low_stock_items(inventory, threshold=5)

    assert result == {"p1": 0, "p2": 4}


def test_no_items_low_stock():
    inventory = {"p1": {}, "p2": {}}
    stock_map = {"p1": 15, "p2": 20}

    with patch("inventory.get_total_stock", side_effect=lambda inv, pid: stock_map[pid]):
        result = get_low_stock_items(inventory, threshold=10)

    assert result == {}


def test_empty_inventory():
    with patch("inventory.get_total_stock") as mock_get_total_stock:
        result = get_low_stock_items({})

    assert result == {}
    mock_get_total_stock.assert_not_called()


def test_single_item_low_stock():
    inventory = {"only": {}}

    with patch("inventory.get_total_stock", return_value=1):
        result = get_low_stock_items(inventory, threshold=5)

    assert result == {"only": 1}


def test_single_item_above_threshold():
    inventory = {"only": {}}

    with patch("inventory.get_total_stock", return_value=6):
        result = get_low_stock_items(inventory, threshold=5)

    assert result == {}


def test_zero_threshold():
    inventory = {"zero": {}, "positive": {}, "negative": {}}
    stock_map = {"zero": 0, "positive": 1, "negative": -2}

    with patch("inventory.get_total_stock", side_effect=lambda inv, pid: stock_map[pid]):
        result = get_low_stock_items(inventory, threshold=0)

    assert result == {"zero": 0, "negative": -2}


def test_negative_threshold():
    inventory = {"zero": {}, "negative": {}}
    stock_map = {"zero": 0, "negative": -3}

    with patch("inventory.get_total_stock", side_effect=lambda inv, pid: stock_map[pid]):
        result = get_low_stock_items(inventory, threshold=-1)

    assert result == {"negative": -3}


def test_float_threshold():
    inventory = {"p1": {}, "p2": {}}
    stock_map = {"p1": 5, "p2": 6}

    with patch("inventory.get_total_stock", side_effect=lambda inv, pid: stock_map[pid]):
        result = get_low_stock_items(inventory, threshold=5.5)

    assert result == {"p1": 5}


def test_does_not_mutate_inventory():
    inventory = {"p1": {"stock": 2}, "p2": {"stock": 20}}
    original = {"p1": {"stock": 2}, "p2": {"stock": 20}}
    stock_map = {"p1": 2, "p2": 20}

    with patch("inventory.get_total_stock", side_effect=lambda inv, pid: stock_map[pid]):
        result = get_low_stock_items(inventory, threshold=10)

    assert result == {"p1": 2}
    assert inventory == original


def test_invalid_inventory_none_raises_type_error():
    with pytest.raises(TypeError):
        get_low_stock_items(None)


def test_invalid_inventory_non_iterable_raises_type_error():
    with pytest.raises(TypeError):
        get_low_stock_items(123)


def test_invalid_threshold_none_raises_type_error():
    inventory = {"p1": {}}

    with patch("inventory.get_total_stock", return_value=5):
        with pytest.raises(TypeError):
            get_low_stock_items(inventory, threshold=None)


def test_invalid_threshold_string_raises_type_error():
    inventory = {"p1": {}}

    with patch("inventory.get_total_stock", return_value=5):
        with pytest.raises(TypeError):
            get_low_stock_items(inventory, threshold="10")


def test_propagates_error_from_get_total_stock():
    inventory = {"p1": {}}

    with patch("inventory.get_total_stock", side_effect=ValueError("invalid stock data")):
        with pytest.raises(ValueError, match="invalid stock data"):
            get_low_stock_items(inventory)
