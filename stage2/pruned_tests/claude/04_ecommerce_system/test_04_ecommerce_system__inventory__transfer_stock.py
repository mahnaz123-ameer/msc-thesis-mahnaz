import pytest
from inventory import transfer_stock


def make_inventory():
    return {"p1": {"w1": 10, "w2": 2}}


def test_transfer_success_message():
    inv = make_inventory()
    assert transfer_stock(inv, "p1", "w1", "w2", 4) == (True, "Stock transferred")


def test_transfer_updates_both_warehouses():
    inv = make_inventory()
    transfer_stock(inv, "p1", "w1", "w2", 4)
    assert inv["p1"]["w1"] == 6
    assert inv["p1"]["w2"] == 6


def test_transfer_total_stock_unchanged():
    inv = make_inventory()
    transfer_stock(inv, "p1", "w1", "w2", 3)
    assert sum(inv["p1"].values()) == 12


def test_transfer_entire_stock():
    inv = make_inventory()
    ok, _ = transfer_stock(inv, "p1", "w1", "w2", 10)
    assert ok is True
    assert inv["p1"].get("w1", 0) == 0
    assert inv["p1"]["w2"] == 12


def test_transfer_to_new_warehouse():
    inv = make_inventory()
    ok, _ = transfer_stock(inv, "p1", "w1", "w3", 5)
    assert ok is True
    assert inv["p1"]["w3"] == 5
    assert inv["p1"]["w1"] == 5


def test_transfer_insufficient_stock():
    inv = make_inventory()
    result = transfer_stock(inv, "p1", "w2", "w1", 3)
    assert result == (False, "Insufficient stock in source warehouse")


def test_transfer_insufficient_stock_leaves_inventory_unchanged():
    inv = make_inventory()
    transfer_stock(inv, "p1", "w2", "w1", 3)
    assert inv == make_inventory()


def test_transfer_from_unknown_warehouse():
    inv = make_inventory()
    assert transfer_stock(inv, "p1", "w9", "w1", 1) == (
        False,
        "Insufficient stock in source warehouse",
    )


def test_transfer_unknown_product():
    inv = make_inventory()
    assert transfer_stock(inv, "p9", "w1", "w2", 1) == (
        False,
        "Insufficient stock in source warehouse",
    )
    assert inv == make_inventory()


def test_transfer_none_quantity_raises():
    with pytest.raises(TypeError):
        transfer_stock(make_inventory(), "p1", "w1", "w2", None)


def test_transfer_string_quantity_raises():
    with pytest.raises(TypeError):
        transfer_stock(make_inventory(), "p1", "w1", "w2", "4")


def test_transfer_none_inventory_raises():
    with pytest.raises(TypeError):
        transfer_stock(None, "p1", "w1", "w2", 1)
