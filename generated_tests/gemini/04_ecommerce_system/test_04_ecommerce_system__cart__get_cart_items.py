import pytest
from cart import get_cart_items


def test_get_cart_items_normal():
    """Test retrieving cart items for an existing user with multiple items."""
    carts = {
        "user_1": {"item_A": 2, "item_B": 1},
        "user_2": {"item_C": 5}
    }
    result = get_cart_items(carts, "user_1")
    assert result == {"item_A": 2, "item_B": 1}


def test_get_cart_items_empty_cart():
    """Test retrieving cart items for an existing user whose cart is empty."""
    carts = {
        "user_1": {},
        "user_2": {"item_A": 1}
    }
    result = get_cart_items(carts, "user_1")
    assert result == {}


def test_get_cart_items_user_not_found():
    """Test retrieving cart items for a user ID that does not exist in carts."""
    carts = {
        "user_1": {"item_A": 2}
    }
    result = get_cart_items(carts, "non_existent_user")
    assert result == {}


def test_get_cart_items_empty_carts_dict():
    """Test retrieving cart items from an empty carts dictionary."""
    carts = {}
    result = get_cart_items(carts, "user_1")
    assert result == {}


def test_get_cart_items_invalid_user_id_type():
    """Test retrieving cart items with a user ID of a different type (e.g., int vs str)."""
    carts = {
        123: {"item_A": 3}
    }
    # Passing string instead of int
    result_str_key = get_cart_items(carts, "123")
    assert result_str_key == {}

    # Passing correct type
    result_int_key = get_cart_items(carts, 123)
    assert result_int_key == {"item_A": 3}
