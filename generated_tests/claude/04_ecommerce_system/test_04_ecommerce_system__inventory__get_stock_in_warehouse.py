import pytest
from inventory import get_stock_in_warehouse


def make_inventory():
    return {"p1": {"w1": 10, "w2": 5}}


def test_stock_in_existing_warehouse():
    assert get_stock_in_warehouse(make_inventory(), "p1", "w1") == 10


def test_stock_in_second_warehouse():
    assert get_stock_in_warehouse(make_inventory(), "p1", "w2") == 5


def test_stock_unknown_warehouse_is_zero():
    assert get_stock_in_warehouse(make_inventory(), "p1", "w9") == 0


def test_stock_unknown_product_is_zero():
    assert get_stock_in_warehouse(make_inventory(), "p9", "w1") == 0


def test_stock_empty_inventory():
    assert get_stock_in_warehouse({}, "p1", "w1") == 0


def test_stock_zero_quantity_warehouse():
    assert get_stock_in_warehouse({"p1": {"w1": 0}}, "p1", "w1") == 0


def test_stock_lookup_does_not_modify_inventory():
    inv = make_inventory()
    get_stock_in_warehouse(inv, "p1", "w9")
    assert inv == make_inventory()


def test_stock_none_inventory_raises():
    with pytest.raises(TypeError):
        get_stock_in_warehouse(None, "p1", "w1")


def test_stock_product_entry_not_dict_raises():
    with pytest.raises(AttributeError):
        get_stock_in_warehouse({"p1": 10}, "p1", "w1")


def test_stock_unhashable_product_id_raises():
    with pytest.raises(TypeError):
        get_stock_in_warehouse(make_inventory(), ["p1"], "w1")
