import pytest
from order import get_order_details


def test_get_order_details_success():
    """Test retrieving an existing order from the orders dictionary."""
    orders = {
        101: {"item": "Laptop", "price": 1200.00},
        102: {"item": "Mouse", "price": 25.50},
    }
    result = get_order_details(orders, 101)
    assert result == {"item": "Laptop", "price": 1200.00}


def test_get_order_details_non_existent():
    """Test retrieving an order ID that does not exist in the orders dictionary."""
    orders = {
        101: {"item": "Laptop", "price": 1200.00},
    }
    result = get_order_details(orders, 999)
    assert result is None


def test_get_order_details_empty_dict():
    """Test retrieving an order from an empty orders dictionary."""
    orders = {}
    result = get_order_details(orders, 101)
    assert result is None


def test_get_order_details_string_keys():
    """Test retrieving an order when keys are strings instead of integers."""
    orders = {
        "ord_abc": {"item": "Keyboard", "price": 75.00},
        "ord_xyz": {"item": "Monitor", "price": 300.00},
    }
    result = get_order_details(orders, "ord_xyz")
    assert result == {"item": "Monitor", "price": 300.00}


def test_get_order_details_none_order_id():
    """Test passing None as the order_id."""
    orders = {
        101: {"item": "Laptop", "price": 1200.00},
        None: {"item": "Mystery Item", "price": 0.00},
    }
    # Can explicitly store/lookup None as a key in Python dicts
    result = get_order_details(orders, None)
    assert result == {"item": "Mystery Item", "price": 0.00}
