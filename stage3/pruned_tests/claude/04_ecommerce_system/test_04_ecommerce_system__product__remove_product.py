import pytest
from product import remove_product


def test_remove_existing_product():
    products = {"p1": {"name": "Phone"}}
    assert remove_product(products, "p1") == (True, "Product removed")
    assert "p1" not in products


def test_remove_keeps_other_products():
    products = {"p1": {"name": "Phone"}, "p2": {"name": "Pen"}}
    remove_product(products, "p1")
    assert products == {"p2": {"name": "Pen"}}


def test_remove_last_product_leaves_empty_catalog():
    products = {"p1": {}}
    remove_product(products, "p1")
    assert products == {}


def test_remove_missing_product():
    products = {"p1": {"name": "Phone"}}
    assert remove_product(products, "p2") == (False, "Product not found")
    assert products == {"p1": {"name": "Phone"}}


def test_remove_from_empty_catalog():
    assert remove_product({}, "p1") == (False, "Product not found")


def test_remove_twice():
    products = {"p1": {}}
    remove_product(products, "p1")
    assert remove_product(products, "p1") == (False, "Product not found")


def test_remove_integer_id():
    products = {1: {"name": "x"}}
    assert remove_product(products, 1) == (True, "Product removed")
    assert products == {}


def test_remove_none_products_raises():
    with pytest.raises(TypeError):
        remove_product(None, "p1")


def test_remove_unhashable_id_raises():
    with pytest.raises(TypeError):
        remove_product({"p1": {}}, ["p1"])
