import pytest
from product import remove_product

def test_remove_product_success():
    """Test successfully removing an existing product."""
    products = {"p1": {"name": "Laptop", "price": 1000}}
    success, message = remove_product(products, "p1")
    
    assert success is True
    assert message == "Product removed"
    assert "p1" not in products
    assert len(products) == 0

def test_remove_product_not_found():
    """Test attempting to remove a product ID that does not exist."""
    products = {"p1": {"name": "Laptop", "price": 1000}}
    success, message = remove_product(products, "p2")
    
    assert success is False
    assert message == "Product not found"
    assert "p1" in products
    assert len(products) == 1

def test_remove_product_empty_catalog():
    """Test attempting to remove a product from an empty catalog."""
    products = {}
    success, message = remove_product(products, "p1")
    
    assert success is False
    assert message == "Product not found"
    assert len(products) == 0

def test_remove_product_none_id():
    """Test attempting to remove a product with None as the product_id."""
    products = {"p1": {"name": "Laptop", "price": 1000}}
    success, message = remove_product(products, None)
    
    assert success is False
    assert message == "Product not found"
    assert "p1" in products

def test_remove_product_multiple_items():
    """Test removing one product among multiple products in the catalog."""
    products = {
        "p1": {"name": "Laptop", "price": 1000},
        "p2": {"name": "Mouse", "price": 25},
        "p3": {"name": "Keyboard", "price": 75}
    }
    success, message = remove_product(products, "p2")
    
    assert success is True
    assert message == "Product removed"
    assert "p2" not in products
    assert "p1" in products
    assert "p3" in products
    assert len(products) == 2
