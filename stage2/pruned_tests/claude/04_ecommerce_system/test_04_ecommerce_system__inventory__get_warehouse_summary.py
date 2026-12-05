import pytest
from inventory import get_warehouse_summary


def test_returns_products_in_given_warehouse():
    inventory = {
        "p1": {"main": 10, "dhaka": 5},
        "p2": {"main": 3},
        "p3": {"dhaka": 7},
    }
    assert get_warehouse_summary(inventory, "main") == {"p1": 10, "p2": 3}


def test_other_warehouse():
    inventory = {
        "p1": {"main": 10, "dhaka": 5},
        "p2": {"main": 3},
        "p3": {"dhaka": 7},
    }
    assert get_warehouse_summary(inventory, "dhaka") == {"p1": 5, "p3": 7}


def test_unknown_warehouse_returns_empty_dict():
    inventory = {"p1": {"main": 10}}
    assert get_warehouse_summary(inventory, "chittagong") == {}


def test_empty_inventory_returns_empty_dict():
    assert get_warehouse_summary({}, "main") == {}


def test_zero_stock_is_included():
    inventory = {"p1": {"main": 0}, "p2": {"main": 4}}
    assert get_warehouse_summary(inventory, "main") == {"p1": 0, "p2": 4}


def test_product_with_no_warehouses_excluded():
    inventory = {"p1": {}, "p2": {"main": 1}}
    assert get_warehouse_summary(inventory, "main") == {"p2": 1}


def test_does_not_modify_inventory():
    inventory = {"p1": {"main": 10, "dhaka": 5}}
    snapshot = {"p1": {"main": 10, "dhaka": 5}}
    get_warehouse_summary(inventory, "main")
    assert inventory == snapshot


def test_returns_new_dict_each_call():
    inventory = {"p1": {"main": 2}}
    result = get_warehouse_summary(inventory, "main")
    result["p1"] = 999
    assert inventory["p1"]["main"] == 2


def test_none_warehouse_id_not_found():
    inventory = {"p1": {"main": 10}}
    assert get_warehouse_summary(inventory, None) == {}


def test_inventory_none_raises():
    with pytest.raises(AttributeError):
        get_warehouse_summary(None, "main")


def test_warehouse_values_not_dict_raises():
    inventory = {"p1": 10}
    with pytest.raises(TypeError):
        get_warehouse_summary(inventory, "main")
