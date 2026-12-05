import pytest
from inventory import add_stock


def test_add_stock_new_product_default_warehouse():
    inventory = {}
    success, message = add_stock(inventory, "prod_1", 10)
    assert success is True
    assert message == "10 units added"
    assert inventory == {"prod_1": {"main": 10}}


def test_add_stock_new_product_custom_warehouse():
    inventory = {}
    success, message = add_stock(inventory, "prod_1", 25, warehouse_id="west")
    assert success is True
    assert message == "25 units added"
    assert inventory == {"prod_1": {"west": 25}}


def test_add_stock_existing_product_same_warehouse_accumulates():
    inventory = {"prod_1": {"main": 10}}
    success, message = add_stock(inventory, "prod_1", 5)
    assert success is True
    assert message == "5 units added"
    assert inventory == {"prod_1": {"main": 15}}


def test_add_stock_existing_product_new_warehouse_preserves_other_warehouses():
    inventory = {"prod_1": {"main": 10}}
    success, message = add_stock(inventory, "prod_1", 7, warehouse_id="east")
    assert success is True
    assert message == "7 units added"
    assert inventory == {"prod_1": {"main": 10, "east": 7}}


def test_add_stock_preserves_other_products():
    inventory = {"prod_1": {"main": 10}}
    success, message = add_stock(inventory, "prod_2", 3)
    assert success is True
    assert message == "3 units added"
    assert inventory == {"prod_1": {"main": 10}, "prod_2": {"main": 3}}


def test_add_stock_multiple_consecutive_calls():
    inventory = {}
    assert add_stock(inventory, "prod_1", 4) == (True, "4 units added")
    assert add_stock(inventory, "prod_1", 6, "main") == (True, "6 units added")
    assert add_stock(inventory, "prod_1", 2, "backup") == (True, "2 units added")
    assert inventory == {"prod_1": {"main": 10, "backup": 2}}


def test_add_stock_minimum_positive_integer():
    inventory = {}
    success, message = add_stock(inventory, "prod_1", 1)
    assert success is True
    assert message == "1 units added"
    assert inventory == {"prod_1": {"main": 1}}


def test_add_stock_large_quantity():
    inventory = {}
    success, message = add_stock(inventory, "prod_1", 1_000_000)
    assert success is True
    assert message == "1000000 units added"
    assert inventory == {"prod_1": {"main": 1_000_000}}


def test_add_stock_float_quantity():
    inventory = {"prod_1": {"main": 1.5}}
    success, message = add_stock(inventory, "prod_1", 2.5)
    assert success is True
    assert message == "2.5 units added"
    assert inventory == {"prod_1": {"main": 4.0}}


def test_add_stock_existing_product_with_empty_warehouse_dict():
    inventory = {"prod_1": {}}
    success, message = add_stock(inventory, "prod_1", 8)
    assert success is True
    assert message == "8 units added"
    assert inventory == {"prod_1": {"main": 8}}


def test_add_stock_existing_warehouse_with_zero_stock():
    inventory = {"prod_1": {"main": 0}}
    success, message = add_stock(inventory, "prod_1", 5)
    assert success is True
    assert message == "5 units added"
    assert inventory == {"prod_1": {"main": 5}}


def test_add_stock_non_string_hashable_ids():
    inventory = {}
    success, message = add_stock(inventory, 101, 12, warehouse_id=2)
    assert success is True
    assert message == "12 units added"
    assert inventory == {101: {2: 12}}


def test_add_stock_empty_string_ids():
    inventory = {}
    success, message = add_stock(inventory, "", 3, warehouse_id="")
    assert success is True
    assert message == "3 units added"
    assert inventory == {"": {"": 3}}


def test_add_stock_zero_quantity_rejected_without_mutation():
    inventory = {"prod_1": {"main": 10}}
    success, message = add_stock(inventory, "prod_1", 0)
    assert success is False
    assert message == "Quantity must be positive"
    assert inventory == {"prod_1": {"main": 10}}


def test_add_stock_zero_quantity_new_product_not_added():
    inventory = {}
    success, message = add_stock(inventory, "prod_1", 0)
    assert success is False
    assert message == "Quantity must be positive"
    assert inventory == {}


def test_add_stock_negative_quantity_rejected_without_mutation():
    inventory = {"prod_1": {"main": 10}}
    success, message = add_stock(inventory, "prod_1", -5)
    assert success is False
    assert message == "Quantity must be positive"
    assert inventory == {"prod_1": {"main": 10}}


def test_add_stock_negative_float_quantity_rejected():
    inventory = {}
    success, message = add_stock(inventory, "prod_1", -0.1)
    assert success is False
    assert message == "Quantity must be positive"
    assert inventory == {}


@pytest.mark.parametrize("invalid_quantity", [None, "5", [1], {"qty": 1}])
def test_add_stock_non_numeric_quantity_raises_type_error(invalid_quantity):
    inventory = {}
    with pytest.raises(TypeError):
        add_stock(inventory, "prod_1", invalid_quantity)


def test_add_stock_none_inventory_raises_type_error():
    with pytest.raises(TypeError):
        add_stock(None, "prod_1", 5)


def test_add_stock_unhashable_product_id_raises_type_error():
    inventory = {}
    with pytest.raises(TypeError):
        add_stock(inventory, ["prod_1"], 5)


def test_add_stock_unhashable_warehouse_id_raises_type_error():
    inventory = {}
    with pytest.raises(TypeError):
        add_stock(inventory, "prod_1", 5, warehouse_id=["main"])


def test_add_stock_invalid_product_entry_raises_attribute_error():
    inventory = {"prod_1": None}
    with pytest.raises(AttributeError):
        add_stock(inventory, "prod_1", 5)
