from product import deactivate_product


def test_deactivate_product_success():
    # Normal case: product exists and is currently active
    products = {
        "p1": {"name": "Laptop", "active": True},
        "p2": {"name": "Mouse", "active": True},
    }
    success, message = deactivate_product(products, "p1")
    
    assert success is True
    assert message == "Product deactivated"
    assert products["p1"]["active"] is False
    # Ensure other products are unaffected
    assert products["p2"]["active"] is True


def test_deactivate_product_already_inactive():
    # Edge case: product exists but is already inactive
    products = {
        "p1": {"name": "Laptop", "active": False}
    }
    success, message = deactivate_product(products, "p1")
    
    assert success is True
    assert message == "Product deactivated"
    assert products["p1"]["active"] is False


def test_deactivate_product_not_found():
    # Invalid input: product_id is not in the dictionary
    products = {
        "p1": {"name": "Laptop", "active": True}
    }
    success, message = deactivate_product(products, "p999")
    
    assert success is False
    assert message == "Product not found"


def test_deactivate_product_empty_catalog():
    # Edge case: empty products dictionary
    products = {}
    success, message = deactivate_product(products, "p1")
    
    assert success is False
    assert message == "Product not found"
