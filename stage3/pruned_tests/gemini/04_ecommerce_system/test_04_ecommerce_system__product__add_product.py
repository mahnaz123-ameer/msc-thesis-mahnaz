import pytest
from product import add_product


def test_add_product_success_empty_catalog():
    products = {}
    ok, msg = add_product(
        products,
        product_id="p1",
        name="Wireless Mouse",
        category="Electronics",
        price=29.99,
        stock=15,
        seller_id="s1",
    )

    assert ok is True
    assert msg == "Product added"
    assert products == {
        "p1": {
            "name": "Wireless Mouse",
            "category": "Electronics",
            "price": 29.99,
            "original_price": 29.99,
            "stock": 15,
            "seller_id": "s1",
            "active": True,
            "ratings": [],
            "sold_count": 0,
        }
    }


def test_add_product_success_non_empty_catalog():
    existing = {
        "name": "Keyboard",
        "category": "Electronics",
        "price": 50,
        "original_price": 50,
        "stock": 5,
        "seller_id": "s0",
        "active": True,
        "ratings": [5],
        "sold_count": 2,
    }
    products = {"p0": existing.copy()}

    ok, msg = add_product(products, "p1", "Desk Lamp", "Home", 40, 10, "s2")

    assert ok is True
    assert msg == "Product added"
    assert "p0" in products
    assert products["p0"] == existing
    assert products["p1"]["name"] == "Desk Lamp"
    assert products["p1"]["original_price"] == 40


def test_add_product_independent_ratings_lists():
    products = {}
    add_product(products, "p1", "Item 1", "Cat", 10, 1, "s1")
    add_product(products, "p2", "Item 2", "Cat", 20, 2, "s1")

    products["p1"]["ratings"].append(5)

    assert products["p1"]["ratings"] == [5]
    assert products["p2"]["ratings"] == []


def test_add_product_zero_stock_allowed():
    products = {}
    ok, msg = add_product(products, "p1", "Out of Stock Item", "Books", 12.5, 0, "s1")

    assert ok is True
    assert msg == "Product added"
    assert products["p1"]["stock"] == 0


def test_add_product_very_small_positive_price():
    products = {}
    ok, msg = add_product(products, "p1", "Penny Item", "Misc", 0.01, 100, "s1")

    assert ok is True
    assert msg == "Product added"
    assert products["p1"]["price"] == 0.01
    assert products["p1"]["original_price"] == 0.01


def test_add_product_large_price_and_stock():
    products = {}
    ok, msg = add_product(products, "p1", "Luxury Watch", "Jewelry", 10**9, 10**6, "s1")

    assert ok is True
    assert msg == "Product added"
    assert products["p1"]["price"] == 10**9
    assert products["p1"]["stock"] == 10**6


def test_add_product_duplicate_id_rejected():
    original_entry = {
        "name": "Original",
        "category": "Cat",
        "price": 15,
        "original_price": 15,
        "stock": 3,
        "seller_id": "s1",
        "active": True,
        "ratings": [],
        "sold_count": 0,
    }
    products = {"p1": original_entry.copy()}

    ok, msg = add_product(products, "p1", "Duplicate", "Other", 99, 50, "s2")

    assert ok is False
    assert msg == "Product already exists"
    assert products["p1"] == original_entry


def test_add_product_zero_price_rejected():
    products = {}
    ok, msg = add_product(products, "p1", "Freebie", "Misc", 0, 5, "s1")

    assert ok is False
    assert msg == "Price must be positive"
    assert products == {}


def test_add_product_negative_price_rejected():
    products = {}
    ok, msg = add_product(products, "p1", "Invalid Price", "Misc", -5.5, 5, "s1")

    assert ok is False
    assert msg == "Price must be positive"
    assert products == {}


def test_add_product_negative_stock_rejected():
    products = {}
    ok, msg = add_product(products, "p1", "Invalid Stock", "Misc", 10, -1, "s1")

    assert ok is False
    assert msg == "Stock cannot be negative"
    assert products == {}


def test_add_product_duplicate_takes_precedence_over_invalid_price_and_stock():
    products = {"p1": {"name": "Existing"}}
    ok, msg = add_product(products, "p1", "New", "Cat", -10, -5, "s1")

    assert ok is False
    assert msg == "Product already exists"
    assert products == {"p1": {"name": "Existing"}}


def test_add_product_invalid_price_takes_precedence_over_invalid_stock():
    products = {}
    ok, msg = add_product(products, "p1", "Item", "Cat", 0, -5, "s1")

    assert ok is False
    assert msg == "Price must be positive"
    assert products == {}


def test_add_product_empty_string_fields():
    products = {}
    ok, msg = add_product(products, "", "", "", 1, 0, "")

    assert ok is True
    assert msg == "Product added"
    assert "" in products
    assert products[""]["name"] == ""
    assert products[""]["category"] == ""
    assert products[""]["seller_id"] == ""


@pytest.mark.parametrize("bad_price", ["10", None])
def test_add_product_non_numeric_price_raises_type_error(bad_price):
    products = {}
    with pytest.raises(TypeError):
        add_product(products, "p1", "Item", "Cat", bad_price, 5, "s1")


@pytest.mark.parametrize("bad_stock", ["5", None])
def test_add_product_non_numeric_stock_raises_type_error(bad_stock):
    products = {}
    with pytest.raises(TypeError):
        add_product(products, "p1", "Item", "Cat", 10, bad_stock, "s1")


def test_add_product_none_catalog_raises_type_error():
    with pytest.raises(TypeError):
        add_product(None, "p1", "Item", "Cat", 10, 5, "s1")
