import pytest
from product import update_price


def test_update_price():
    products = {"p1": {"price": 100, "original_price": 100}}
    assert update_price(products, "p1", 150) == (True, "Price updated")
    assert products["p1"]["price"] == 150


def test_original_price_not_changed():
    products = {"p1": {"price": 100, "original_price": 100}}
    update_price(products, "p1", 80)
    assert products["p1"]["original_price"] == 100


def test_small_positive_price():
    products = {"p1": {"price": 100}}
    assert update_price(products, "p1", 0.01)[0] is True


def test_product_not_found():
    assert update_price({}, "p1", 10) == (False, "Product not found")


def test_zero_price():
    products = {"p1": {"price": 100}}
    assert update_price(products, "p1", 0) == (False, "Price must be positive")
    assert products["p1"]["price"] == 100


def test_negative_price():
    products = {"p1": {"price": 100}}
    assert update_price(products, "p1", -10) == (False, "Price must be positive")
    assert products["p1"]["price"] == 100


def test_not_found_checked_first():
    assert update_price({}, "p1", -1) == (False, "Product not found")


def test_non_numeric_price_raises():
    with pytest.raises(TypeError):
        update_price({"p1": {"price": 1}}, "p1", "10")
