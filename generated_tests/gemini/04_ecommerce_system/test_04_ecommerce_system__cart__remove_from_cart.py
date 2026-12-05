import pytest
from cart import remove_from_cart


def test_remove_single_item_from_cart():
    carts = {"user1": {"prod1": 2}}

    success, message = remove_from_cart(carts, "user1", "prod1")

    assert success is True
    assert message == "Item removed"
    assert carts == {"user1": {}}


def test_remove_one_of_multiple_items_preserves_others():
    carts = {"user1": {"prod1": 1, "prod2": 3, "prod3": 5}}

    success, message = remove_from_cart(carts, "user1", "prod2")

    assert success is True
    assert message == "Item removed"
    assert carts == {"user1": {"prod1": 1, "prod3": 5}}


def test_remove_item_does_not_affect_other_users():
    carts = {
        "user1": {"prod1": 1, "prod2": 2},
        "user2": {"prod1": 4},
    }

    success, message = remove_from_cart(carts, "user1", "prod1")

    assert success is True
    assert message == "Item removed"
    assert carts == {
        "user1": {"prod2": 2},
        "user2": {"prod1": 4},
    }


def test_remove_same_item_twice_returns_false_second_time():
    carts = {"user1": {"prod1": 1}}

    first_result = remove_from_cart(carts, "user1", "prod1")
    second_result = remove_from_cart(carts, "user1", "prod1")

    assert first_result == (True, "Item removed")
    assert second_result == (False, "Item not in cart")
    assert carts == {"user1": {}}


def test_remove_from_empty_carts():
    carts = {}

    success, message = remove_from_cart(carts, "user1", "prod1")

    assert success is False
    assert message == "Item not in cart"
    assert carts == {}


def test_remove_when_user_not_in_carts():
    carts = {"user1": {"prod1": 1}}

    success, message = remove_from_cart(carts, "user2", "prod1")

    assert success is False
    assert message == "Item not in cart"
    assert carts == {"user1": {"prod1": 1}}


def test_remove_when_user_cart_is_empty():
    carts = {"user1": {}}

    success, message = remove_from_cart(carts, "user1", "prod1")

    assert success is False
    assert message == "Item not in cart"
    assert carts == {"user1": {}}


def test_remove_when_product_not_in_user_cart():
    carts = {"user1": {"prod1": 2}}

    success, message = remove_from_cart(carts, "user1", "prod99")

    assert success is False
    assert message == "Item not in cart"
    assert carts == {"user1": {"prod1": 2}}


def test_remove_with_integer_and_zero_keys():
    carts = {0: {0: 1, 42: 3}}

    success, message = remove_from_cart(carts, 0, 0)

    assert success is True
    assert message == "Item removed"
    assert carts == {0: {42: 3}}


def test_remove_with_empty_string_keys():
    carts = {"": {"": 1}}

    success, message = remove_from_cart(carts, "", "")

    assert success is True
    assert message == "Item removed"
    assert carts == {"": {}}


def test_remove_with_none_carts_raises_type_error():
    with pytest.raises(TypeError):
        remove_from_cart(None, "user1", "prod1")


def test_remove_with_none_user_cart_raises_type_error():
    carts = {"user1": None}

    with pytest.raises(TypeError):
        remove_from_cart(carts, "user1", "prod1")


def test_remove_with_set_user_cart_raises_type_error():
    carts = {"user1": {"prod1"}}

    with pytest.raises(TypeError):
        remove_from_cart(carts, "user1", "prod1")


def test_remove_with_unhashable_user_id_raises_type_error():
    carts = {"user1": {"prod1": 1}}

    with pytest.raises(TypeError):
        remove_from_cart(carts, ["user1"], "prod1")


def test_remove_with_unhashable_product_id_raises_type_error():
    carts = {"user1": {"prod1": 1}}

    with pytest.raises(TypeError):
        remove_from_cart(carts, "user1", ["prod1"])
