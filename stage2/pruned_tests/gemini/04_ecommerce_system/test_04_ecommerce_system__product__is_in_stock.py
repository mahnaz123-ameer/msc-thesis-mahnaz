import pytest
from product import is_in_stock


def test_product_in_stock():
    """Test when the product exists and has stock greater than 0."""
    products = {
        101: {"name": "Laptop", "stock": 5},
        102: {"name": "Mouse", "stock": 10},
    }
    assert is_in_stock(products, 101) is True
    assert is_in_stock(products, 102) is True


def test_product_out_of_stock():
    """Test when the product exists but stock is 0."""
    products = {
        101: {"name": "Laptop", "stock": 0},
    }
    assert is_in_stock(products, 101) is False


def test_product_negative_stock():
    """Test when the product exists with negative stock (edge case)."""
    products = {
        101: {"name": "Laptop", "stock": -2},
    }
    assert is_in_stock(products, 101) is False


def test_product_not_found():
    """Test when the product_id does not exist in the products dictionary."""
    products = {
        101: {"name": "Laptop", "stock": 5},
    }
    assert is_in_stock(products, 999) is False


def test_empty_products_dictionary():
    """Test with an empty products dictionary."""
    products = {}
    assert is_in_stock(products, 101) is False


def test_invalid_product_id_type():
    """Test with a product_id of a different type than the dictionary keys."""
    products = {
        "101": {"name": "Laptop", "stock": 5},
    }
    # Integer key vs String key
    assert is_in_stock(products, 101) is False
    assert is_in_stock(products, "101") is True
