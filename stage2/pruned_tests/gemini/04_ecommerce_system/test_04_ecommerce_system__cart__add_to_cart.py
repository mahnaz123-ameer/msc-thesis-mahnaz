import pytest

from cart import add_to_cart


def test_add_new_product_for_new_user():
    carts = {}
    success, message = add_to_cart(carts, "user1", "prod1", 2, 10.0)

    assert success is True
    assert message == "Added to cart"
    assert carts == {"user1": {"prod1": {"quantity": 2, "price": 10.0}}}


def test_add_another_product_for_existing_user():
    carts = {"user1": {"prod1": {"quantity": 1, "price": 5.0}}}
    success, message = add_to_cart(carts, "user1", "prod2", 3, 12.5)

    assert success is True
    assert message == "Added to cart"
    assert carts == {
        "user1": {
            "prod1": {"quantity": 1, "price": 5.0},
            "prod2": {"quantity": 3, "price": 12.5},
        }
    }


def test_increment_quantity_for_existing_product():
    carts = {"user1": {"prod1": {"quantity": 2, "price": 10.0}}}
    success, message = add_to_cart(carts, "user1", "prod1", 3, 10.0)

    assert success is True
    assert message == "Added to cart"
    assert carts["user1"]["prod1"] == {"quantity": 5, "price": 10.0}


def test_increment_existing_product_preserves_original_price():
    carts = {"user1": {"prod1": {"quantity": 1, "price": 10.0}}}
    success, message = add_to_cart(carts, "user1", "prod1", 2, 25.0)

    assert success is True
    assert message == "Added to cart"
    assert carts["user1"]["prod1"] == {"quantity": 3, "price": 10.0}


def test_multiple_users_isolated_carts():
    carts = {}
    add_to_cart(carts, "user1", "prod1", 1, 10.0)
    add_to_cart(carts, "user2", "prod1", 4, 15.0)

    assert carts == {
        "user1": {"prod1": {"quantity": 1, "price": 10.0}},
        "user2": {"prod1": {"quantity": 4, "price": 15.0}},
    }


def test_minimum_positive_quantity_and_small_price():
    carts = {}
    success, message = add_to_cart(carts, "user1", "prod1", 1, 0.01)

    assert success is True
    assert message == "Added to cart"
    assert carts["user1"]["prod1"] == {"quantity": 1, "price": 0.01}


def test_large_quantity_and_price():
    carts = {}
    success, message = add_to_cart(carts, "user1", "prod1", 10**6, 10**9)

    assert success is True
    assert message == "Added to cart"
    assert carts["user1"]["prod1"] == {"quantity": 10**6, "price": 10**9}


def test_non_string_hashable_ids():
    carts = {}
    success, message = add_to_cart(carts, 101, 202, 2, 9.99)

    assert success is True
    assert message == "Added to cart"
    assert carts == {101: {202: {"quantity": 2, "price": 9.99}}}


def test_empty_string_ids():
    carts = {}
    success, message = add_to_cart(carts, "", "", 1, 1.0)

    assert success is True
    assert message == "Added to cart"
    assert carts == {"": {"": {"quantity": 1, "price": 1.0}}}


def test_zero_quantity_rejected_without_mutating_carts():
    carts = {}
    success, message = add_to_cart(carts, "user1", "prod1", 0, 10.0)

    assert success is False
    assert message == "Quantity must be positive"
    assert carts == {}


def test_negative_quantity_rejected_without_mutating_carts():
    carts = {"user1": {"prod1": {"quantity": 2, "price": 10.0}}}
    success, message = add_to_cart(carts, "user1", "prod1", -3, 10.0)

    assert success is False
    assert message == "Quantity must be positive"
    assert carts == {"user1": {"prod1": {"quantity": 2, "price": 10.0}}}


def test_zero_price_rejected_without_mutating_carts():
    carts = {}
    success, message = add_to_cart(carts, "user1", "prod1", 1, 0)

    assert success is False
    assert message == "Invalid price"
    assert carts == {}


def test_negative_price_rejected_without_mutating_carts():
    carts = {"user1": {"prod1": {"quantity": 2, "price": 10.0}}}
    success, message = add_to_cart(carts, "user1", "prod1", 1, -5.0)

    assert success is False
    assert message == "Invalid price"
    assert carts == {"user1": {"prod1": {"quantity": 2, "price": 10.0}}}


def test_invalid_quantity_and_invalid_price_returns_quantity_error_first():
    carts = {}
    success, message = add_to_cart(carts, "user1", "prod1", 0, -1.0)

    assert success is False
    assert message == "Quantity must be positive"
    assert carts == {}


@pytest.mark.parametrize("bad_quantity", [None, "2", []])
def test_non_numeric_quantity_raises_type_error(bad_quantity):
    carts = {}
    with pytest.raises(TypeError):
        add_to_cart(carts, "user1", "prod1", bad_quantity, 10.0)


@pytest.mark.parametrize("bad_price", [None, "10.0", []])
def test_non_numeric_price_raises_type_error(bad_price):
    carts = {}
    with pytest.raises(TypeError):
        add_to_cart(carts, "user1", "prod1", 1, bad_price)


def test_unhashable_user_id_raises_type_error():
    carts = {}
    with pytest.raises(TypeError):
        add_to_cart(carts, ["user1"], "prod1", 1, 10.0)


def test_unhashable_product_id_raises_type_error():
    carts = {}
    with pytest.raises(TypeError):
        add_to_cart(carts, "user1", ["prod1"], 1, 10.0)


def test_none_carts_raises_type_error():
    with pytest.raises(TypeError):
        add_to_cart(None, "user1", "prod1", 1, 10.0)
