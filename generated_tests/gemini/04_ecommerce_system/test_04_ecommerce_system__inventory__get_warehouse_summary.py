import copy
import pytest
from inventory import get_warehouse_summary


def test_normal_multiple_products_partial_match():
    inventory = {
        "P001": {"WH-A": 10, "WH-B": 5},
        "P002": {"WH-B": 20},
        "P003": {"WH-A": 0, "WH-C": 15},
    }
    assert get_warehouse_summary(inventory, "WH-A") == {"P001": 10, "P003": 0}


def test_normal_all_products_match():
    inventory = {
        "P001": {"WH-1": 12},
        "P002": {"WH-1": 3, "WH-2": 8},
    }
    assert get_warehouse_summary(inventory, "WH-1") == {"P001": 12, "P002": 3}


def test_normal_single_product():
    inventory = {"P001": {"WH-1": 42}}
    assert get_warehouse_summary(inventory, "WH-1") == {"P001": 42}


def test_normal_non_string_ids():
    inventory = {
        101: {1: 7, 2: 4},
        102: {2: 9},
    }
    assert get_warehouse_summary(inventory, 1) == {101: 7}


def test_does_not_mutate_input():
    inventory = {
        "P001": {"WH-A": 5, "WH-B": 2},
        "P002": {"WH-B": 9},
    }
    original = copy.deepcopy(inventory)
    result = get_warehouse_summary(inventory, "WH-A")
    assert result == {"P001": 5}
    assert inventory == original


def test_edge_empty_inventory():
    assert get_warehouse_summary({}, "WH-A") == {}


def test_edge_products_with_empty_warehouses():
    inventory = {"P001": {}, "P002": {}}
    assert get_warehouse_summary(inventory, "WH-A") == {}


def test_edge_warehouse_not_found():
    inventory = {
        "P001": {"WH-A": 10},
        "P002": {"WH-B": 20},
    }
    assert get_warehouse_summary(inventory, "WH-Z") == {}


def test_edge_zero_stock_included():
    inventory = {"P001": {"WH-A": 0}}
    assert get_warehouse_summary(inventory, "WH-A") == {"P001": 0}


def test_edge_none_stock_value_preserved():
    inventory = {"P001": {"WH-A": None}}
    assert get_warehouse_summary(inventory, "WH-A") == {"P001": None}


def test_edge_empty_string_and_none_warehouse_id():
    inventory = {
        "P001": {"": 4, None: 6},
        "P002": {"WH-A": 1},
    }
    assert get_warehouse_summary(inventory, "") == {"P001": 4}
    assert get_warehouse_summary(inventory, None) == {"P001": 6}


def test_edge_negative_and_float_quantities():
    inventory = {
        "P001": {"WH-A": -3},
        "P002": {"WH-A": 2.5},
    }
    assert get_warehouse_summary(inventory, "WH-A") == {"P001": -3, "P002": 2.5}


def test_invalid_inventory_none():
    with pytest.raises(AttributeError):
        get_warehouse_summary(None, "WH-A")


@pytest.mark.parametrize("bad_inventory", [[], "not_a_dict", 123])
def test_invalid_inventory_non_mapping(bad_inventory):
    with pytest.raises(AttributeError):
        get_warehouse_summary(bad_inventory, "WH-A")


@pytest.mark.parametrize("bad_wh", [None, 42])
def test_invalid_warehouse_entry_non_iterable(bad_wh):
    inventory = {"P001": bad_wh}
    with pytest.raises(TypeError):
        get_warehouse_summary(inventory, "WH-A")


def test_invalid_warehouse_entry_list_matching():
    inventory = {"P001": ["WH-A"]}
    with pytest.raises(AttributeError):
        get_warehouse_summary(inventory, "WH-A")


@pytest.mark.parametrize("unhashable_id", [[], {}, {"a": 1}])
def test_invalid_unhashable_warehouse_id(unhashable_id):
    inventory = {"P001": {"WH-A": 5}}
    with pytest.raises(TypeError):
        get_warehouse_summary(inventory, unhashable_id)
