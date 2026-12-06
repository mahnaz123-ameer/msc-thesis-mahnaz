from cart import get_cart_product_ids


def test_get_cart_product_ids_normal():
    # Normal case: user has a cart with multiple products
    carts = {
        "user_1": {
            "prod_A": 2,
            "prod_B": 1,
            "prod_C": 5
        }
    }
    result = get_cart_product_ids(carts, "user_1")
    # Order depends on dictionary keys, which are preserved in Python 3.7+
    assert result == ["prod_A", "prod_B", "prod_C"]


def test_get_cart_product_ids_empty_cart():
    # Edge case: user exists but cart is empty
    carts = {
        "user_1": {}
    }
    result = get_cart_product_ids(carts, "user_1")
    assert result == []


def test_get_cart_product_ids_user_not_found():
    # Edge case: user_id does not exist in carts
    carts = {
        "user_1": {
            "prod_A": 1
        }
    }
    result = get_cart_product_ids(carts, "user_2")
    assert result == []


def test_get_cart_product_ids_empty_carts_dict():
    # Edge case: carts dictionary is completely empty
    carts = {}
    result = get_cart_product_ids(carts, "user_1")
    assert result == []


def test_get_cart_product_ids_multiple_users():
    # Normal case: multiple users present, ensure correct user is queried
    carts = {
        "user_1": {
            "prod_A": 1
        },
        "user_2": {
            "prod_B": 3,
            "prod_C": 4
        }
    }
    result = get_cart_product_ids(carts, "user_2")
    assert result == ["prod_B", "prod_C"]
