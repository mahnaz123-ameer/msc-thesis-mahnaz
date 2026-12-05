import pytest
from cart import add_to_cart


def test_add_new_user_and_product():
    carts = {}
    assert add_to_cart(carts, "u1", "p1", 2, 10.0) == (True, "Added to cart")
    assert carts == {"u1": {"p1": {"quantity": 2, "price": 10.0}}}


def test_add_second_product():
    carts = {}
    add_to_cart(carts, "u1", "p1", 1, 10)
    add_to_cart(carts, "u1", "p2", 3, 5)
    assert carts["u1"]["p2"] == {"quantity": 3, "price": 5}
    assert len(carts["u1"]) == 2


def test_add_existing_product_increments_quantity():
    carts = {}
    add_to_cart(carts, "u1", "p1", 2, 10)
    add_to_cart(carts, "u1", "p1", 3, 10)
    assert carts["u1"]["p1"]["quantity"] == 5


def test_existing_product_price_not_updated():
    carts = {}
    add_to_cart(carts, "u1", "p1", 1, 10)
    add_to_cart(carts, "u1", "p1", 1, 99)
    assert carts["u1"]["p1"]["price"] == 10


def test_separate_users():
    carts = {}
    add_to_cart(carts, "u1", "p1", 1, 10)
    add_to_cart(carts, "u2", "p1", 4, 10)
    assert carts["u1"]["p1"]["quantity"] == 1
    assert carts["u2"]["p1"]["quantity"] == 4


def test_existing_user_cart_preserved():
    carts = {"u1": {"p9": {"quantity": 1, "price": 2}}}
    add_to_cart(carts, "u1", "p1", 1, 10)
    assert "p9" in carts["u1"]


@pytest.mark.parametrize("qty", [0, -1, -10])
def test_non_positive_quantity(qty):
    carts = {}
    assert add_to_cart(carts, "u1", "p1", qty, 10) == (False, "Quantity must be positive")
    assert carts == {}


@pytest.mark.parametrize("price", [0, -0.01, -5])
def test_non_positive_price(price):
    carts = {}
    assert add_to_cart(carts, "u1", "p1", 1, price) == (False, "Invalid price")
    assert carts == {}


def test_quantity_checked_before_price():
    assert add_to_cart({}, "u1", "p1", 0, 0) == (False, "Quantity must be positive")


def test_small_positive_price():
    carts = {}
    assert add_to_cart(carts, "u1", "p1", 1, 0.01)[0] is True


def test_quantity_none_raises():
    with pytest.raises(TypeError):
        add_to_cart({}, "u1", "p1", None, 10)


def test_price_string_raises():
    with pytest.raises(TypeError):
        add_to_cart({}, "u1", "p1", 1, "10")


def test_none_carts_raises():
    with pytest.raises(TypeError):
        add_to_cart(None, "u1", "p1", 1, 10)
