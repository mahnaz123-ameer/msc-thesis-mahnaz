import pytest
from order import has_order_been_delivered


def test_order_delivered_true():
    """Test when the order exists and its status is 'delivered'."""
    orders = {
        "order_123": {"status": "delivered"},
        "order_456": {"status": "pending"}
    }
    assert has_order_been_delivered(orders, "order_123") is True


def test_order_delivered_false_status():
    """Test when the order exists but its status is not 'delivered'."""
    orders = {
        "order_123": {"status": "delivered"},
        "order_456": {"status": "pending"},
        "order_789": {"status": "shipped"}
    }
    assert has_order_been_delivered(orders, "order_456") is False
    assert has_order_been_delivered(orders, "order_789") is False


def test_order_not_found():
    """Test when the order_id does not exist in the orders dictionary."""
    orders = {
        "order_123": {"status": "delivered"}
    }
    assert has_order_been_delivered(orders, "non_existent_id") is False


def test_empty_orders_dictionary():
    """Test with an empty orders dictionary."""
    orders = {}
    assert has_order_been_delivered(orders, "order_123") is False


def test_invalid_order_id_type():
    """Test passing an invalid order_id type (e.g., None or int instead of str)."""
    orders = {
        "123": {"status": "delivered"}
    }
    assert has_order_been_delivered(orders, 123) is False
    assert has_order_been_delivered(orders, None) is False
