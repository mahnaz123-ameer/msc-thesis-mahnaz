import pytest
from cart import is_cart_empty


def test_cart_empty_user_not_in_carts():
    """Test when the user_id does not exist in the carts dictionary."""
    carts = {}
    user_id = 1
    assert is_cart_empty(carts, user_id) is True


def test_cart_empty_user_has_empty_dict():
    """Test when the user_id exists and maps to an empty dictionary."""
    carts = {1: {}}
    user_id = 1
    assert is_cart_empty(carts, user_id) is True


def test_cart_not_empty():
    """Test when the user_id exists and maps to a non-empty dictionary."""
    carts = {1: {"item_1": 2}}
    user_id = 1
    assert is_cart_empty(carts, user_id) is False


def test_multiple_users_cart_state():
    """Test with multiple users in the carts dictionary to ensure proper isolation."""
    carts = {
        1: {},
        2: {"item_abc": 1},
        3: {"item_xyz": 5}
    }
    assert is_cart_empty(carts, 1) is True
    assert is_cart_empty(carts, 2) is False
    assert is_cart_empty(carts, 3) is False
    assert is_cart_empty(carts, 999) is True


def test_different_user_id_types():
    """Test with non-integer user_id types like strings."""
    carts = {
        "user_abc": {},
        "user_xyz": {"item_1": 1}
    }
    assert is_cart_empty(carts, "user_abc") is True
    assert is_cart_empty(carts, "user_xyz") is False
    assert is_cart_empty(carts, "non_existent") is True
