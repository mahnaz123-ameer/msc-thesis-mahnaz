from inventory import get_total_stock


def test_get_total_stock_normal():
    """Test getting total stock for a product across multiple warehouses."""
    inventory = {
        "prod_1": {"warehouse_a": 10, "warehouse_b": 15, "warehouse_c": 5}
    }
    assert get_total_stock(inventory, "prod_1") == 30


def test_get_total_stock_single_warehouse():
    """Test getting total stock when the product is in only one warehouse."""
    inventory = {
        "prod_1": {"warehouse_a": 42}
    }
    assert get_total_stock(inventory, "prod_1") == 42


def test_get_total_stock_product_not_found():
    """Test when the product ID does not exist in the inventory."""
    inventory = {
        "prod_1": {"warehouse_a": 10}
    }
    assert get_total_stock(inventory, "non_existent") == 0


def test_get_total_stock_empty_inventory():
    """Test when the inventory dictionary is empty."""
    inventory = {}
    assert get_total_stock(inventory, "prod_1") == 0


def test_get_total_stock_empty_warehouse_dict():
    """Test when the product exists but has an empty warehouse dictionary."""
    inventory = {
        "prod_1": {}
    }
    assert get_total_stock(inventory, "prod_1") == 0


def test_get_total_stock_zero_and_negative_quantities():
    """Test stock calculation with zero and negative quantities (edge cases)."""
    inventory = {
        "prod_1": {"warehouse_a": 50, "warehouse_b": 0, "warehouse_c": -5}
    }
    assert get_total_stock(inventory, "prod_1") == 45
