import pytest
from cart import calculate_cart_subtotal

def test_calculate_cart_subtotal_normal(monkeypatch):
    """Test normal calculation of cart subtotal for a user with multiple items."""
    mock_carts = {
        "user_1": {
            "item_1": {"price": 10.0, "quantity": 2},
            "item_2": {"price": 5.5, "quantity": 4}
        }
    }
    monkeypatch.setattr("cart.get_cart_items", lambda carts, uid: carts.get(uid, {}))
    
    subtotal = calculate_cart_subtotal(mock_carts, "user_1")
    # (10.0 * 2) + (5.5 * 4) = 20.0 + 22.0 = 42.0
    assert subtotal == 42.0

def test_calculate_cart_subtotal_floating_point_rounding(monkeypatch):
    """Test proper rounding of floating point arithmetic in subtotal calculation."""
    mock_carts = {
        "user_1": {
            "item_1": {"price": 19.99, "quantity": 3},
            "item_2": {"price": 3.33, "quantity": 1}
        }
    }
    monkeypatch.setattr("cart.get_cart_items", lambda carts, uid: carts.get(uid, {}))
    
    subtotal = calculate_cart_subtotal(mock_carts, "user_1")
    # (19.99 * 3) + (3.33 * 1) = 59.97 + 3.33 = 63.30
    assert subtotal == 63.30

def test_calculate_cart_subtotal_empty_cart(monkeypatch):
    """Test subtotal calculation when the user's cart is empty."""
    mock_carts = {
        "user_1": {}
    }
    monkeypatch.setattr("cart.get_cart_items", lambda carts, uid: carts.get(uid, {}))
    
    subtotal = calculate_cart_subtotal(mock_carts, "user_1")
    assert subtotal == 0.0

def test_calculate_cart_subtotal_user_not_found(monkeypatch):
    """Test subtotal calculation when the user_id does not exist in carts."""
    mock_carts = {}
    monkeypatch.setattr("cart.get_cart_items", lambda carts, uid: carts.get(uid, {}))
    
    subtotal = calculate_cart_subtotal(mock_carts, "nonexistent_user")
    assert subtotal == 0.0

def test_calculate_cart_subtotal_invalid_items_structure(monkeypatch):
    """Test invalid input where items structure is not a dictionary (e.g., missing price or quantity keys)."""
    mock_carts = {
        "user_1": {
            "item_1": {"invalid_key": 10.0}
        }
    }
    monkeypatch.setattr("cart.get_cart_items", lambda carts, uid: carts.get(uid, {}))
    
    with pytest.raises(KeyError):
        calculate_cart_subtotal(mock_carts, "user_1")

def test_calculate_cart_subtotal_invalid_types(monkeypatch):
    """Test invalid input types for price and quantity (e.g., string types)."""
    mock_carts = {
        "user_1": {
            "item_1": {"price": "ten", "quantity": "two"}
        }
    }
    monkeypatch.setattr("cart.get_cart_items", lambda carts, uid: carts.get(uid, {}))
    
    with pytest.raises(TypeError):
        calculate_cart_subtotal(mock_carts, "user_1")
