import pytest
from product import update_stock


def test_increase_stock():
    products = {"p1": {"stock": 10}}
    assert update_stock(products, "p1", 5) == (True, "Stock updated to 15")
    assert products["p1"]["stock"] == 15


def test_decrease_stock():
    products = {"p1": {"stock": 10}}
    assert update_stock(products, "p1", -4) == (True, "Stock updated to 6")


def test_decrease_to_zero():
    products = {"p1": {"stock": 3}}
    assert update_stock(products, "p1", -3) == (True, "Stock updated to 0")
    assert products["p1"]["stock"] == 0


def test_zero_change():
    products = {"p1": {"stock": 3}}
    assert update_stock(products, "p1", 0) == (True, "Stock updated to 3")


def test_insufficient_stock():
    products = {"p1": {"stock": 3}}
    assert update_stock(products, "p1", -4) == (False, "Insufficient stock")
    assert products["p1"]["stock"] == 3


def test_product_not_found():
    assert update_stock({}, "p1", 5) == (False, "Product not found")


def test_non_numeric_change_raises():
    with pytest.raises(TypeError):
        update_stock({"p1": {"stock": 3}}, "p1", "5")


def test_missing_stock_key_raises():
    with pytest.raises(KeyError):
        update_stock({"p1": {}}, "p1", 5)
