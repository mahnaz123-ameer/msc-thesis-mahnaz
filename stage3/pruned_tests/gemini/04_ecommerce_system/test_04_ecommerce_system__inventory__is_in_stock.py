import pytest
from inventory import is_in_stock


def test_in_stock_sufficient_quantity():
    # Normal case: stock is more than needed
    inventory = {"prod_1": 10}
    assert is_in_stock(inventory, "prod_1", 5) is True


def test_in_stock_exact_quantity():
    # Normal case: stock equals needed quantity
    inventory = {"prod_1": 5}
    assert is_in_stock(inventory, "prod_1", 5) is True


def test_in_stock_default_quantity():
    # Normal case: default quantity needed is 1, and stock is 1 or more
    inventory = {"prod_1": 1}
    assert is_in_stock(inventory, "prod_1") is True


def test_out_of_stock_insufficient_quantity():
    # Normal case: stock is less than needed
    inventory = {"prod_1": 2}
    assert is_in_stock(inventory, "prod_1", 5) is False


def test_out_of_stock_zero_stock():
    # Edge case: stock is 0
    inventory = {"prod_1": 0}
    assert is_in_stock(inventory, "prod_1", 1) is False


def test_out_of_stock_missing_product():
    # Edge case: product_id not in inventory
    inventory = {"prod_1": 10}
    assert is_in_stock(inventory, "prod_2", 1) is False


def test_in_stock_zero_quantity_needed():
    # Edge case: quantity needed is 0 (should be in stock regardless)
    inventory = {"prod_1": 0}
    assert is_in_stock(inventory, "prod_1", 0) is True


def test_invalid_inventory_type():
    # Invalid input: inventory is not a dict (depends on get_total_stock implementation, but usually raises TypeError)
    with pytest.raises(Exception):
        is_in_stock(None, "prod_1", 1)


def test_invalid_quantity_types():
    # Invalid input: quantity_needed is of an incompatible type (e.g., string)
    inventory = {"prod_1": 10}
    with pytest.raises(Exception):
        is_in_stock(inventory, "prod_1", "five")
