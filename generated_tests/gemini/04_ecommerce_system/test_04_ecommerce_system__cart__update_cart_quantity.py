from unittest.mock import patch

import pytest

from cart import update_cart_quantity


def test_update_cart_quantity_normal_increase():
    carts = {"user1": {"prod1": {"quantity": 1, "price": 10.0}}}
    success, message = update_cart_quantity(carts, "user1", "prod1", 5)
    assert success is True
    assert message == "Quantity updated"
    assert carts["user1"]["prod1"]["quantity"] == 5
    assert carts["user1"]["prod1"]["price"] == 10.0


def test_update_cart_quantity_normal_decrease():
    carts = {"user1": {"prod1": {"quantity": 5}}}
    success, message = update_cart_quantity(carts, "user1", "prod1", 2)
    assert success is True
    assert message == "Quantity updated"
    assert carts["user1"]["prod1"]["quantity"] == 2


def test_update_cart_quantity_same_value():
    carts = {"user1": {"prod1": {"quantity": 3}}}
    success, message = update_cart_quantity(carts, "user1", "prod1", 3)
    assert success is True
    assert message == "Quantity updated"
    assert carts["user1"]["prod1"]["quantity"] == 3


def test_update_cart_quantity_does_not_affect_other_items_or_users():
    carts = {
        "user1": {
            "prod1": {"quantity": 1},
            "prod2": {"quantity": 4},
        },
        "user2": {
            "prod1": {"quantity": 7},
        },
    }
    success, message = update_cart_quantity(carts, "user1", "prod1", 10)
    assert (success, message) == (True, "Quantity updated")
    assert carts["user1"]["prod1"]["quantity"] == 10
    assert carts["user1"]["prod2"]["quantity"] == 4
    assert carts["user2"]["prod1"]["quantity"] == 7


def test_update_cart_quantity_minimum_positive():
    carts = {"user1": {"prod1": {"quantity": 3}}}
    success, message = update_cart_quantity(carts, "user1", "prod1", 1)
    assert (success, message) == (True, "Quantity updated")
    assert carts["user1"]["prod1"]["quantity"] == 1


def test_update_cart_quantity_large_value():
    carts = {"user1": {"prod1": {"quantity": 1}}}
    success, message = update_cart_quantity(carts, "user1", "prod1", 10**6)
    assert (success, message) == (True, "Quantity updated")
    assert carts["user1"]["prod1"]["quantity"] == 10**6


def test_update_cart_quantity_float_positive():
    carts = {"user1": {"prod1": {"quantity": 1}}}
    success, message = update_cart_quantity(carts, "user1", "prod1", 2.5)
    assert (success, message) == (True, "Quantity updated")
    assert carts["user1"]["prod1"]["quantity"] == 2.5


def test_update_cart_quantity_zero_calls_remove_from_cart():
    carts = {"user1": {"prod1": {"quantity": 2}}}
    with patch("cart.remove_from_cart", return_value=(True, "Removed")) as mock_remove:
        result = update_cart_quantity(carts, "user1", "prod1", 0)
    mock_remove.assert_called_once_with(carts, "user1", "prod1")
    assert result == (True, "Removed")


def test_update_cart_quantity_negative_calls_remove_from_cart():
    carts = {"user1": {"prod1": {"quantity": 2}}}
    with patch("cart.remove_from_cart", return_value=(True, "Removed")) as mock_remove:
        result = update_cart_quantity(carts, "user1", "prod1", -3)
    mock_remove.assert_called_once_with(carts, "user1", "prod1")
    assert result == (True, "Removed")


def test_update_cart_quantity_zero_float_calls_remove_from_cart():
    carts = {"user1": {"prod1": {"quantity": 2}}}
    with patch("cart.remove_from_cart", return_value=(True, "Removed")) as mock_remove:
        result = update_cart_quantity(carts, "user1", "prod1", 0.0)
    mock_remove.assert_called_once_with(carts, "user1", "prod1")
    assert result == (True, "Removed")


def test_update_cart_quantity_empty_carts():
    carts = {}
    success, message = update_cart_quantity(carts, "user1", "prod1", 2)
    assert success is False
    assert message == "Item not in cart"


def test_update_cart_quantity_user_not_in_carts():
    carts = {"other_user": {"prod1": {"quantity": 2}}}
    success, message = update_cart_quantity(carts, "user1", "prod1", 2)
    assert success is False
    assert message == "Item not in cart"


def test_update_cart_quantity_empty_user_cart():
    carts = {"user1": {}}
    success, message = update_cart_quantity(carts, "user1", "prod1", 2)
    assert success is False
    assert message == "Item not in cart"


def test_update_cart_quantity_product_not_in_user_cart():
    carts = {"user1": {"other_prod": {"quantity": 2}}}
    success, message = update_cart_quantity(carts, "user1", "prod1", 2)
    assert success is False
    assert message == "Item not in cart"


def test_update_cart_quantity_missing_item_with_non_positive_quantity_does_not_call_remove():
    carts = {"user1": {}}
    with patch("cart.remove_from_cart") as mock_remove:
        success, message = update_cart_quantity(carts, "user1", "prod1", 0)
    mock_remove.assert_not_called()
    assert success is False
    assert message == "Item not in cart"


def test_update_cart_quantity_none_carts_raises_type_error():
    with pytest.raises(TypeError):
        update_cart_quantity(None, "user1", "prod1", 2)


def test_update_cart_quantity_none_user_cart_raises_type_error():
    carts = {"user1": None}
    with pytest.raises(TypeError):
        update_cart_quantity(carts, "user1", "prod1", 2)


def test_update_cart_quantity_invalid_product_entry_raises_type_error():
    carts = {"user1": {"prod1": None}}
    with pytest.raises(TypeError):
        update_cart_quantity(carts, "user1", "prod1", 2)


def test_update_cart_quantity_none_quantity_raises_type_error():
    carts = {"user1": {"prod1": {"quantity": 1}}}
    with pytest.raises(TypeError):
        update_cart_quantity(carts, "user1", "prod1", None)


def test_update_cart_quantity_string_quantity_raises_type_error():
    carts = {"user1": {"prod1": {"quantity": 1}}}
    with pytest.raises(TypeError):
        update_cart_quantity(carts, "user1", "prod1", "5")


def test_update_cart_quantity_unhashable_user_id_raises_type_error():
    carts = {"user1": {"prod1": {"quantity": 1}}}
    with pytest.raises(TypeError):
        update_cart_quantity(carts, ["user1"], "prod1", 2)


def test_update_cart_quantity_unhashable_product_id_raises_type_error():
    carts = {"user1": {"prod1": {"quantity": 1}}}
    with pytest.raises(TypeError):
        update_cart_quantity(carts, "user1", ["prod1"], 2)
