from decimal import Decimal
import math
import pytest
from product import update_price


def test_update_price_normal_float():
    products = {
        "p1": {"name": "Keyboard", "price": 50.0, "stock": 10},
        "p2": {"name": "Mouse", "price": 25.0, "stock": 5},
    }

    success, message = update_price(products, "p1", 59.99)

    assert success is True
    assert message == "Price updated"
    assert products["p1"]["price"] == 59.99
    assert products["p1"]["name"] == "Keyboard"
    assert products["p1"]["stock"] == 10
    assert products["p2"]["price"] == 25.0


def test_update_price_normal_integer():
    products = {"p1": {"name": "Monitor", "price": 200}}

    success, message = update_price(products, "p1", 250)

    assert success is True
    assert message == "Price updated"
    assert products["p1"]["price"] == 250


def test_update_price_same_value():
    products = {"p1": {"price": 19.99}}

    success, message = update_price(products, "p1", 19.99)

    assert success is True
    assert message == "Price updated"
    assert products["p1"]["price"] == 19.99


def test_update_price_decimal():
    products = {"p1": {"price": Decimal("10.00")}}

    success, message = update_price(products, "p1", Decimal("12.50"))

    assert success is True
    assert message == "Price updated"
    assert products["p1"]["price"] == Decimal("12.50")


def test_update_price_adds_price_key_when_missing():
    products = {"p1": {"name": "Cable"}}

    success, message = update_price(products, "p1", 9.99)

    assert success is True
    assert message == "Price updated"
    assert products["p1"] == {"name": "Cable", "price": 9.99}


def test_update_price_integer_product_id():
    products = {101: {"price": 15.0}}

    success, message = update_price(products, 101, 20.0)

    assert success is True
    assert message == "Price updated"
    assert products[101]["price"] == 20.0


def test_update_price_small_positive():
    products = {"p1": {"price": 10.0}}

    success, message = update_price(products, "p1", 0.0001)

    assert success is True
    assert message == "Price updated"
    assert products["p1"]["price"] == 0.0001


def test_update_price_large_positive():
    products = {"p1": {"price": 10.0}}

    success, message = update_price(products, "p1", 10**9)

    assert success is True
    assert message == "Price updated"
    assert products["p1"]["price"] == 10**9


def test_update_price_product_not_found_empty_dict():
    products = {}

    success, message = update_price(products, "p1", 10.0)

    assert success is False
    assert message == "Product not found"
    assert products == {}


def test_update_price_product_not_found_non_empty_dict():
    products = {"p1": {"price": 10.0}}

    success, message = update_price(products, "p2", 20.0)

    assert success is False
    assert message == "Product not found"
    assert products == {"p1": {"price": 10.0}}


def test_update_price_product_not_found_takes_precedence_over_invalid_price():
    products = {"p1": {"price": 10.0}}

    success, message = update_price(products, "missing", -5.0)

    assert success is False
    assert message == "Product not found"
    assert products["p1"]["price"] == 10.0


@pytest.mark.parametrize("invalid_price", [0, 0.0, -0.0, -0.01, -100, Decimal("0"), Decimal("-1.5")])
def test_update_price_non_positive_price(invalid_price):
    products = {"p1": {"price": 42.0}}

    success, message = update_price(products, "p1", invalid_price)

    assert success is False
    assert message == "Price must be positive"
    assert products["p1"]["price"] == 42.0


def test_update_price_negative_infinity():
    products = {"p1": {"price": 10.0}}

    success, message = update_price(products, "p1", float("-inf"))

    assert success is False
    assert message == "Price must be positive"
    assert products["p1"]["price"] == 10.0


def test_update_price_positive_infinity():
    products = {"p1": {"price": 10.0}}

    success, message = update_price(products, "p1", float("inf"))

    assert success is True
    assert message == "Price updated"
    assert math.isinf(products["p1"]["price"])


def test_update_price_invalid_price_type_raises_type_error():
    products = {"p1": {"price": 10.0}}

    with pytest.raises(TypeError):
        update_price(products, "p1", "20.00")

    with pytest.raises(TypeError):
        update_price(products, "p1", None)

    assert products["p1"]["price"] == 10.0


def test_update_price_none_products_raises_type_error():
    with pytest.raises(TypeError):
        update_price(None, "p1", 10.0)


def test_update_price_unhashable_product_id_raises_type_error():
    products = {"p1": {"price": 10.0}}

    with pytest.raises(TypeError):
        update_price(products, ["p1"], 15.0)


def test_update_price_non_mapping_product_entry_raises_type_error():
    products = {"p1": None}

    with pytest.raises(TypeError):
        update_price(products, "p1", 15.0)
