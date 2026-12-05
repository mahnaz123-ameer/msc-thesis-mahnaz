import pytest
from product import add_product


def test_add_valid_product():
    products = {}
    assert add_product(products, "p1", "Phone", "electronics", 20000, 15, "s1") == (True, "Product added")
    assert products["p1"] == {
        "name": "Phone",
        "category": "electronics",
        "price": 20000,
        "original_price": 20000,
        "stock": 15,
        "seller_id": "s1",
        "active": True,
        "ratings": [],
        "sold_count": 0,
    }


def test_zero_stock_allowed():
    products = {}
    assert add_product(products, "p1", "X", "c", 10, 0, "s1") == (True, "Product added")
    assert products["p1"]["stock"] == 0


def test_ratings_lists_are_independent():
    products = {}
    add_product(products, "p1", "A", "c", 1, 1, "s")
    add_product(products, "p2", "B", "c", 1, 1, "s")
    products["p1"]["ratings"].append(5)
    assert products["p2"]["ratings"] == []


def test_duplicate_product():
    products = {"p1": {"name": "Old"}}
    assert add_product(products, "p1", "New", "c", 10, 1, "s") == (False, "Product already exists")
    assert products["p1"] == {"name": "Old"}


def test_zero_price():
    products = {}
    assert add_product(products, "p1", "X", "c", 0, 1, "s") == (False, "Price must be positive")
    assert products == {}


def test_negative_price():
    assert add_product({}, "p1", "X", "c", -1, 1, "s") == (False, "Price must be positive")


def test_negative_stock():
    products = {}
    assert add_product(products, "p1", "X", "c", 10, -1, "s") == (False, "Stock cannot be negative")
    assert products == {}


def test_validation_order():
    assert add_product({"p1": {}}, "p1", "X", "c", -1, -1, "s") == (False, "Product already exists")
    assert add_product({}, "p1", "X", "c", -1, -1, "s") == (False, "Price must be positive")


def test_fractional_price():
    products = {}
    assert add_product(products, "p1", "X", "c", 0.5, 1, "s")[0] is True


def test_non_numeric_price_raises():
    with pytest.raises(TypeError):
        add_product({}, "p1", "X", "c", "10", 1, "s")


def test_non_numeric_stock_raises():
    with pytest.raises(TypeError):
        add_product({}, "p1", "X", "c", 10, None, "s")
