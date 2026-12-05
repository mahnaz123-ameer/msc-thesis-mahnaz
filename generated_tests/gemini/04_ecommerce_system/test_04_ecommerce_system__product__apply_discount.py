import pytest
from product import apply_discount


def test_apply_discount_normal():
    products = {
        "p1": {"original_price": 100.0, "price": 100.0},
    }
    success, message = apply_discount(products, "p1", 20)
    assert success is True
    assert message == "Discount applied. New price: 80.0"
    assert products["p1"]["price"] == 80.0
    assert products["p1"]["original_price"] == 100.0


def test_apply_discount_float_percentage():
    products = {
        "p1": {"original_price": 200.0, "price": 200.0},
    }
    success, message = apply_discount(products, "p1", 12.5)
    assert success is True
    assert message == "Discount applied. New price: 175.0"
    assert products["p1"]["price"] == 175.0


def test_apply_discount_rounding_two_decimals():
    products = {
        "p1": {"original_price": 19.99, "price": 19.99},
    }
    success, message = apply_discount(products, "p1", 15)
    assert success is True
    assert message == "Discount applied. New price: 16.99"
    assert products["p1"]["price"] == 16.99


def test_apply_discount_reapplies_from_original_price():
    products = {
        "p1": {"original_price": 100.0, "price": 50.0},
    }
    success, message = apply_discount(products, "p1", 10)
    assert success is True
    assert message == "Discount applied. New price: 90.0"
    assert products["p1"]["price"] == 90.0


def test_apply_discount_does_not_affect_other_products():
    products = {
        "p1": {"original_price": 100.0, "price": 100.0},
        "p2": {"original_price": 50.0, "price": 50.0},
    }
    success, _ = apply_discount(products, "p1", 25)
    assert success is True
    assert products["p1"]["price"] == 75.0
    assert products["p2"] == {"original_price": 50.0, "price": 50.0}


def test_apply_discount_zero_percent_boundary():
    products = {
        "p1": {"original_price": 49.95, "price": 40.0},
    }
    success, message = apply_discount(products, "p1", 0)
    assert success is True
    assert message == "Discount applied. New price: 49.95"
    assert products["p1"]["price"] == 49.95


def test_apply_discount_ninety_percent_boundary():
    products = {
        "p1": {"original_price": 100.0, "price": 100.0},
    }
    success, message = apply_discount(products, "p1", 90)
    assert success is True
    assert message == "Discount applied. New price: 10.0"
    assert products["p1"]["price"] == 10.0


def test_apply_discount_zero_original_price():
    products = {
        "p1": {"original_price": 0.0, "price": 0.0},
    }
    success, message = apply_discount(products, "p1", 50)
    assert success is True
    assert message == "Discount applied. New price: 0.0"
    assert products["p1"]["price"] == 0.0


def test_apply_discount_small_price_rounds_to_zero():
    products = {
        "p1": {"original_price": 0.01, "price": 0.01},
    }
    success, message = apply_discount(products, "p1", 90)
    assert success is True
    assert message == "Discount applied. New price: 0.0"
    assert products["p1"]["price"] == 0.0


def test_apply_discount_integer_product_id():
    products = {
        1: {"original_price": 80, "price": 80},
    }
    success, message = apply_discount(products, 1, 25)
    assert success is True
    assert message == "Discount applied. New price: 60.0"
    assert products[1]["price"] == 60.0


def test_apply_discount_product_not_found():
    products = {
        "p1": {"original_price": 100.0, "price": 100.0},
    }
    success, message = apply_discount(products, "missing", 20)
    assert success is False
    assert message == "Product not found"
    assert products["p1"]["price"] == 100.0


def test_apply_discount_empty_products_dict():
    products = {}
    success, message = apply_discount(products, "p1", 10)
    assert success is False
    assert message == "Product not found"


def test_apply_discount_negative_discount():
    products = {
        "p1": {"original_price": 100.0, "price": 100.0},
    }
    success, message = apply_discount(products, "p1", -1)
    assert success is False
    assert message == "Discount must be between 0 and 90%"
    assert products["p1"]["price"] == 100.0


def test_apply_discount_slightly_below_zero():
    products = {
        "p1": {"original_price": 100.0, "price": 100.0},
    }
    success, message = apply_discount(products, "p1", -0.01)
    assert success is False
    assert message == "Discount must be between 0 and 90%"
    assert products["p1"]["price"] == 100.0


def test_apply_discount_above_ninety():
    products = {
        "p1": {"original_price": 100.0, "price": 100.0},
    }
    success, message = apply_discount(products, "p1", 90.01)
    assert success is False
    assert message == "Discount must be between 0 and 90%"
    assert products["p1"]["price"] == 100.0


def test_apply_discount_hundred_percent():
    products = {
        "p1": {"original_price": 100.0, "price": 100.0},
    }
    success, message = apply_discount(products, "p1", 100)
    assert success is False
    assert message == "Discount must be between 0 and 90%"
    assert products["p1"]["price"] == 100.0


def test_apply_discount_infinite_discount():
    products = {
        "p1": {"original_price": 100.0, "price": 100.0},
    }
    success, message = apply_discount(products, "p1", float("inf"))
    assert success is False
    assert message == "Discount must be between 0 and 90%"


def test_apply_discount_non_numeric_discount_raises_type_error():
    products = {
        "p1": {"original_price": 100.0, "price": 100.0},
    }
    with pytest.raises(TypeError):
        apply_discount(products, "p1", "20")


def test_apply_discount_none_discount_raises_type_error():
    products = {
        "p1": {"original_price": 100.0, "price": 100.0},
    }
    with pytest.raises(TypeError):
        apply_discount(products, "p1", None)


def test_apply_discount_none_products_raises_type_error():
    with pytest.raises(TypeError):
        apply_discount(None, "p1", 10)


def test_apply_discount_missing_original_price_key_raises_key_error():
    products = {
        "p1": {"price": 100.0},
    }
    with pytest.raises(KeyError):
        apply_discount(products, "p1", 10)


def test_apply_discount_non_numeric_original_price_raises_type_error():
    products = {
        "p1": {"original_price": "100.0", "price": 100.0},
    }
    with pytest.raises(TypeError):
        apply_discount(products, "p1", 10)
