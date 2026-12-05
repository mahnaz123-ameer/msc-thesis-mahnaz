import pytest
from inventory import remove_stock


def test_remove_from_default_warehouse():
    inventory = {"p1": {"main": 10}}
    assert remove_stock(inventory, "p1", 4) == (True, "Stock removed")
    assert inventory["p1"]["main"] == 6


def test_remove_from_specific_warehouse():
    inventory = {"p1": {"main": 10, "dhaka": 5}}
    assert remove_stock(inventory, "p1", 2, warehouse_id="dhaka") == (True, "Stock removed")
    assert inventory["p1"] == {"main": 10, "dhaka": 3}


def test_remove_exact_amount_leaves_zero():
    inventory = {"p1": {"main": 5}}
    assert remove_stock(inventory, "p1", 5) == (True, "Stock removed")
    assert inventory["p1"]["main"] == 0


def test_remove_zero_quantity():
    inventory = {"p1": {"main": 5}}
    assert remove_stock(inventory, "p1", 0) == (True, "Stock removed")
    assert inventory["p1"]["main"] == 5


def test_insufficient_stock():
    inventory = {"p1": {"main": 3}}
    assert remove_stock(inventory, "p1", 4) == (False, "Insufficient stock")
    assert inventory["p1"]["main"] == 3


def test_product_not_found():
    inventory = {"p1": {"main": 3}}
    assert remove_stock(inventory, "p2", 1) == (False, "Product not found")
    assert "p2" not in inventory


def test_missing_warehouse_treated_as_zero_stock():
    inventory = {"p1": {"main": 3}}
    assert remove_stock(inventory, "p1", 1, warehouse_id="dhaka") == (False, "Insufficient stock")
    assert "dhaka" not in inventory["p1"]


def test_missing_warehouse_with_zero_quantity_creates_entry():
    inventory = {"p1": {}}
    assert remove_stock(inventory, "p1", 0, warehouse_id="dhaka") == (True, "Stock removed")
    assert inventory["p1"]["dhaka"] == 0


def test_negative_quantity_increases_stock():
    # The function does not validate negative quantities.
    inventory = {"p1": {"main": 3}}
    assert remove_stock(inventory, "p1", -2) == (True, "Stock removed")
    assert inventory["p1"]["main"] == 5


def test_empty_inventory():
    assert remove_stock({}, "p1", 1) == (False, "Product not found")


def test_non_numeric_quantity_raises():
    inventory = {"p1": {"main": 3}}
    with pytest.raises(TypeError):
        remove_stock(inventory, "p1", "2")
