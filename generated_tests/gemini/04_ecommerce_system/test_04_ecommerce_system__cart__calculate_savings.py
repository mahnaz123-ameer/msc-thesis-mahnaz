import pytest
from cart import calculate_savings

# We need to mock or define get_cart_items if it is called within calculate_savings.
# Since cart.py imports or uses get_cart_items, we can monkeypatch it or inject it 
# depending on how cart.py is structured. Assuming get_cart_items is defined in 
# the 'cart' module, we can patch it using pytest's monkeypatch fixture.

@pytest.fixture(autouse=True)
def mock_get_cart_items(monkeypatch):
    # A dummy implementation of get_cart_items for testing purposes
    def dummy_get_cart_items(carts, user_id):
        if user_id in carts:
            return carts[user_id]
        return {}
    
    # Check if get_cart_items exists in cart module, if so, patch it.
    import cart
    if hasattr(cart, 'get_cart_items'):
        monkeypatch.setattr(cart, 'get_cart_items', dummy_get_cart_items)


def test_calculate_savings_normal():
    # Normal case where items are discounted (original price > cart price)
    carts = {
        "user_1": {
            "prod_A": {"price": 80.0, "quantity": 2},
            "prod_B": {"price": 50.0, "quantity": 1}
        }
    }
    original_prices = {
        "prod_A": 100.0,
        "prod_B": 60.0
    }
    # Savings: (100 - 80) * 2 + (60 - 50) * 1 = 20 * 2 + 10 * 1 = 40 + 10 = 50.0
    savings = calculate_savings(carts, "user_1", original_prices)
    assert savings == 50.0


def test_calculate_savings_no_discounts():
    # Original price equals cart price (no savings)
    carts = {
        "user_1": {
            "prod_A": {"price": 100.0, "quantity": 2}
        }
    }
    original_prices = {
        "prod_A": 100.0
    }
    savings = calculate_savings(carts, "user_1", original_prices)
    assert savings == 0.0


def test_calculate_savings_missing_original_price():
    # If a product is not in original_prices, it defaults to the item's current price
    carts = {
        "user_1": {
            "prod_A": {"price": 80.0, "quantity": 2},
            "prod_C": {"price": 30.0, "quantity": 3}
        }
    }
    original_prices = {
        "prod_A": 100.0
        # prod_C is missing from original_prices
    }
    # Savings for prod_A: (100 - 80) * 2 = 40
    # Savings for prod_C: (30 - 30) * 3 = 0
    savings = calculate_savings(carts, "user_1", original_prices)
    assert savings == 40.0


def test_calculate_savings_negative_savings_clamped_to_zero():
    # If cart price is somehow higher than original price, savings should not be negative
    carts = {
        "user_1": {
            "prod_A": {"price": 120.0, "quantity": 1}
        }
    }
    original_prices = {
        "prod_A": 100.0
    }
    # Raw savings: (100 - 120) * 1 = -20, max(0, -20) -> 0.0
    savings = calculate_savings(carts, "user_1", original_prices)
    assert savings == 0.0


def test_calculate_savings_empty_cart():
    # User has an empty cart
    carts = {
        "user_1": {}
    }
    original_prices = {
        "prod_A": 100.0
    }
    savings = calculate_savings(carts, "user_1", original_prices)
    assert savings == 0.0


def test_calculate_savings_user_not_found():
    # User ID does not exist in carts
    carts = {
        "user_1": {"prod_A": {"price": 80.0, "quantity": 1}}
    }
    original_prices = {
        "prod_A": 100.0
    }
    savings = calculate_savings(carts, "non_existent_user", original_prices)
    assert savings == 0.0


def test_calculate_savings_floating_point_precision():
    # Test floating point accuracy handling with round()
    carts = {
        "user_1": {
            "prod_A": {"price": 10.15, "quantity": 3}
        }
    }
    original_prices = {
        "prod_A": 13.35
    }
    # (13.35 - 10.15) * 3 = 3.20 * 3 = 9.60
    savings = calculate_savings(carts, "user_1", original_prices)
    assert savings == 9.60
