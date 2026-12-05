import pytest

from inventory import remove_stock


def test_remove_stock_default_warehouse_success():
    inventory = {"prod_1": {"main": 10}}
    success, message = remove_stock(inventory, "prod_1", 4)
    assert (success, message) == (True, "Stock removed")
    assert inventory["prod_1"]["main"] == 6


def test_remove_stock_specific_warehouse_success():
    inventory = {"prod_1": {"main": 10, "west": 25}, "prod_2": {"west": 8}}
    success, message = remove_stock(inventory, "prod_1", 5, warehouse_id="west")
    assert (success, message) == (True, "Stock removed")
    assert inventory["prod_1"]["west"] == 20
    assert inventory["prod_1"]["main"] == 10
    assert inventory["prod_2"]["west"] == 8


def test_remove_stock_sequential_removals():
    inventory = {"prod_1": {"main": 10}}
    assert remove_stock(inventory, "prod_1", 3) == (True, "Stock removed")
    assert remove_stock(inventory, "prod_1", 4) == (True, "Stock removed")
    assert inventory["prod_1"]["main"] == 3


def test_remove_stock_exact_available_quantity():
    inventory = {"prod_1": {"main": 5}}
    success, message = remove_stock(inventory, "prod_1", 5)
    assert (success, message) == (True, "Stock removed")
    assert inventory["prod_1"]["main"] == 0


def test_remove_stock_zero_quantity_existing_warehouse():
    inventory = {"prod_1": {"main": 5}}
    success, message = remove_stock(inventory, "prod_1", 0)
    assert (success, message) == (True, "Stock removed")
    assert inventory["prod_1"]["main"] == 5


def test_remove_stock_zero_quantity_zero_stock():
    inventory = {"prod_1": {"main": 0}}
    success, message = remove_stock(inventory, "prod_1", 0)
    assert (success, message) == (True, "Stock removed")
    assert inventory["prod_1"]["main"] == 0


def test_remove_stock_zero_quantity_missing_warehouse():
    inventory = {"prod_1": {"main": 5}}
    success, message = remove_stock(inventory, "prod_1", 0, warehouse_id="east")
    assert (success, message) == (True, "Stock removed")
    assert inventory["prod_1"]["east"] == 0


def test_remove_stock_product_not_found():
    inventory = {"prod_1": {"main": 10}}
    success, message = remove_stock(inventory, "unknown", 2)
    assert (success, message) == (False, "Product not found")
    assert inventory == {"prod_1": {"main": 10}}


def test_remove_stock_empty_inventory():
    inventory = {}
    success, message = remove_stock(inventory, "prod_1", 1)
    assert (success, message) == (False, "Product not found")
    assert inventory == {}


def test_remove_stock_missing_warehouse_positive_quantity():
    inventory = {"prod_1": {"main": 10}}
    success, message = remove_stock(inventory, "prod_1", 1, warehouse_id="east")
    assert (success, message) == (False, "Insufficient stock")
    assert "east" not in inventory["prod_1"]


def test_remove_stock_insufficient_stock():
    inventory = {"prod_1": {"main": 3}}
    success, message = remove_stock(inventory, "prod_1", 5)
    assert (success, message) == (False, "Insufficient stock")
    assert inventory["prod_1"]["main"] == 3


def test_remove_stock_zero_available_positive_quantity():
    inventory = {"prod_1": {"main": 0}}
    success, message = remove_stock(inventory, "prod_1", 1)
    assert (success, message) == (False, "Insufficient stock")
    assert inventory["prod_1"]["main"] == 0


def test_remove_stock_float_quantities():
    inventory = {"prod_1": {"main": 5.5}}
    success, message = remove_stock(inventory, "prod_1", 2.5)
    assert (success, message) == (True, "Stock removed")
    assert inventory["prod_1"]["main"] == pytest.approx(3.0)


def test_remove_stock_large_quantity():
    inventory = {"prod_1": {"main": 10**9}}
    success, message = remove_stock(inventory, "prod_1", 10**9 - 1)
    assert (success, message) == (True, "Stock removed")
    assert inventory["prod_1"]["main"] == 1


def test_remove_stock_negative_quantity_increases_stock():
    inventory = {"prod_1": {"main": 5}}
    success, message = remove_stock(inventory, "prod_1", -3)
    assert (success, message) == (True, "Stock removed")
    assert inventory["prod_1"]["main"] == 8


def test_remove_stock_invalid_inventory_none():
    with pytest.raises(TypeError):
        remove_stock(None, "prod_1", 1)


def test_remove_stock_invalid_product_entry_not_mapping():
    inventory = {"prod_1": None}
    with pytest.raises(AttributeError):
        remove_stock(inventory, "prod_1", 1)


def test_remove_stock_invalid_quantity_string():
    inventory = {"prod_1": {"main": 10}}
    with pytest.raises(TypeError):
        remove_stock(inventory, "prod_1", "5")


def test_remove_stock_invalid_quantity_none():
    inventory = {"prod_1": {"main": 10}}
    with pytest.raises(TypeError):
        remove_stock(inventory, "prod_1", None)


def test_remove_stock_unhashable_product_id():
    inventory = {"prod_1": {"main": 10}}
    with pytest.raises(TypeError):
        remove_stock(inventory, ["prod_1"], 1)


def test_remove_stock_unhashable_warehouse_id():
    inventory = {"prod_1": {"main": 10}}
    with pytest.raises(TypeError):
        remove_stock(inventory, "prod_1", 1, warehouse_id=["main"])
