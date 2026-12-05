import pytest
from cart import clear_cart


def test_clear_cart_normal():
    # Normal case: cart exists with items and gets cleared
    carts = {
        101: {"item_1": 2, "item_2": 5}
    }
    success, message = clear_cart(carts, 101)
    
    assert success is True
    assert message == "Cart cleared"
    assert carts[101] == {}


def test_clear_cart_already_empty():
    # Edge case: cart exists but is already empty
    carts = {
        102: {}
    }
    success, message = clear_cart(carts, 102)
    
    assert success is True
    assert message == "Cart cleared"
    assert carts[102] == {}


def test_clear_cart_not_found():
    # Invalid input: user_id does not exist in carts dictionary
    carts = {
        101: {"item_1": 1}
    }
    success, message = clear_cart(carts, 999)
    
    assert success is False
    assert message == "Cart not found"
    # Ensure original carts dictionary was not modified
    assert carts == {101: {"item_1": 1}}


def test_clear_cart_empty_carts_dict():
    # Edge case: carts dictionary is completely empty
    carts = {}
    success, message = clear_cart(carts, 1)
    
    assert success is False
    assert message == "Cart not found"
    assert carts == {}


def test_clear_cart_different_data_types():
    # Edge case: string user_id vs integer user_id
    carts = {
        "user_123": {"apple": 4}
    }
    
    # Searching with integer instead of string key
    success, message = clear_cart(carts, 123)
    assert success is False
    assert message == "Cart not found"
    
    # Searching with correct string key
    success, message = clear_cart(carts, "user_123")
    assert success is True
    assert message == "Cart cleared"
    assert carts["user_123"] == {}
