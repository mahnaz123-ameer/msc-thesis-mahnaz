import pytest
from unittest.mock import call, patch

from inventory import get_out_of_stock_items


def test_mixed_stock_returns_only_zero_stock_items():
    inventory = {"p1": 10, "p2": 0, "p3": 5, "p4": 0}
    stock_map = {"p1": 10, "p2": 0, "p3": 5, "p4": 0}

    with patch("inventory.get_total_stock", side_effect=lambda inv, pid: stock_map[pid]) as mock_total:
        result = get_out_of_stock_items(inventory)

    assert result == ["p2", "p4"]
    assert mock_total.call_args_list == [
        call(inventory, "p1"),
        call(inventory, "p2"),
        call(inventory, "p3"),
        call(inventory, "p4"),
    ]


def test_all_items_out_of_stock():
    inventory = {"a": 0, "b": 0, "c": 0}

    with patch("inventory.get_total_stock", return_value=0):
        result = get_out_of_stock_items(inventory)

    assert result == ["a", "b", "c"]


def test_no_items_out_of_stock():
    inventory = {"a": 1, "b": 2, "c": 100}
    stock_map = {"a": 1, "b": 2, "c": 100}

    with patch("inventory.get_total_stock", side_effect=lambda inv, pid: stock_map[pid]):
        result = get_out_of_stock_items(inventory)

    assert result == []


def test_single_item_out_of_stock():
    inventory = {"only": 0}

    with patch("inventory.get_total_stock", return_value=0):
        result = get_out_of_stock_items(inventory)

    assert result == ["only"]


def test_single_item_in_stock():
    inventory = {"only": 3}

    with patch("inventory.get_total_stock", return_value=3):
        result = get_out_of_stock_items(inventory)

    assert result == []


def test_empty_inventory_returns_empty_list():
    inventory = {}

    with patch("inventory.get_total_stock") as mock_total:
        result = get_out_of_stock_items(inventory)

    assert result == []
    mock_total.assert_not_called()


def test_integer_product_ids():
    inventory = {101: 0, 102: 4, 103: 0}
    stock_map = {101: 0, 102: 4, 103: 0}

    with patch("inventory.get_total_stock", side_effect=lambda inv, pid: stock_map[pid]):
        result = get_out_of_stock_items(inventory)

    assert result == [101, 103]


def test_negative_stock_not_treated_as_zero():
    inventory = {"neg": -1, "zero": 0, "pos": 2}
    stock_map = {"neg": -1, "zero": 0, "pos": 2}

    with patch("inventory.get_total_stock", side_effect=lambda inv, pid: stock_map[pid]):
        result = get_out_of_stock_items(inventory)

    assert result == ["zero"]


def test_float_zero_and_fractional_stock():
    inventory = {"f_zero": 0.0, "f_pos": 0.5}
    stock_map = {"f_zero": 0.0, "f_pos": 0.5}

    with patch("inventory.get_total_stock", side_effect=lambda inv, pid: stock_map[pid]):
        result = get_out_of_stock_items(inventory)

    assert result == ["f_zero"]


def test_non_numeric_stock_values_not_equal_to_zero():
    inventory = {"none_val": None, "str_zero": "0", "zero": 0}
    stock_map = {"none_val": None, "str_zero": "0", "zero": 0}

    with patch("inventory.get_total_stock", side_effect=lambda inv, pid: stock_map[pid]):
        result = get_out_of_stock_items(inventory)

    assert result == ["zero"]


def test_non_dict_iterable_inventory():
    inventory = ["p1", "p2", "p3"]
    stock_map = {"p1": 0, "p2": 5, "p3": 0}

    with patch("inventory.get_total_stock", side_effect=lambda inv, pid: stock_map[pid]):
        result = get_out_of_stock_items(inventory)

    assert result == ["p1", "p3"]


def test_does_not_mutate_inventory():
    inventory = {"p1": 0, "p2": 5}
    snapshot = dict(inventory)

    with patch("inventory.get_total_stock", side_effect=lambda inv, pid: inv[pid]):
        get_out_of_stock_items(inventory)

    assert inventory == snapshot


@pytest.mark.parametrize("invalid_inventory", [None, 123, 3.14, object()])
def test_non_iterable_inventory_raises_type_error(invalid_inventory):
    with pytest.raises(TypeError):
        get_out_of_stock_items(invalid_inventory)


def test_propagates_exception_from_get_total_stock():
    inventory = {"p1": 0}

    with patch("inventory.get_total_stock", side_effect=ValueError("invalid stock")):
        with pytest.raises(ValueError, match="invalid stock"):
            get_out_of_stock_items(inventory)
