import pytest

from cart import validate_stock_availability


def test_all_items_in_stock():
    carts = {
        "user1": {
            "p1": {"quantity": 2},
            "p2": {"quantity": 1},
        }
    }
    products = {
        "p1": {"stock": 5},
        "p2": {"stock": 3},
    }
    assert validate_stock_availability(carts, "user1", products) == []


def test_single_item_out_of_stock():
    carts = {"user1": {"p1": {"quantity": 4}}}
    products = {"p1": {"stock": 2}}
    assert validate_stock_availability(carts, "user1", products) == ["p1"]


def test_mixed_in_stock_and_out_of_stock():
    carts = {
        "user1": {
            "p1": {"quantity": 1},
            "p2": {"quantity": 5},
            "p3": {"quantity": 2},
            "p4": {"quantity": 10},
        }
    }
    products = {
        "p1": {"stock": 5},
        "p2": {"stock": 3},
        "p3": {"stock": 2},
        "p4": {"stock": 0},
    }
    assert validate_stock_availability(carts, "user1", products) == ["p2", "p4"]


def test_all_items_out_of_stock():
    carts = {
        "user1": {
            "p1": {"quantity": 3},
            "p2": {"quantity": 2},
        }
    }
    products = {
        "p1": {"stock": 1},
        "p2": {"stock": 0},
    }
    assert validate_stock_availability(carts, "user1", products) == ["p1", "p2"]


def test_product_missing_from_catalog():
    carts = {
        "user1": {
            "p1": {"quantity": 1},
            "missing": {"quantity": 1},
        }
    }
    products = {"p1": {"stock": 5}}
    assert validate_stock_availability(carts, "user1", products) == ["missing"]


def test_exact_stock_match():
    carts = {"user1": {"p1": {"quantity": 5}}}
    products = {"p1": {"stock": 5}}
    assert validate_stock_availability(carts, "user1", products) == []


def test_zero_stock_with_positive_quantity():
    carts = {"user1": {"p1": {"quantity": 1}}}
    products = {"p1": {"stock": 0}}
    assert validate_stock_availability(carts, "user1", products) == ["p1"]


def test_zero_stock_with_zero_quantity():
    carts = {"user1": {"p1": {"quantity": 0}}}
    products = {"p1": {"stock": 0}}
    assert validate_stock_availability(carts, "user1", products) == []


def test_negative_stock():
    carts = {"user1": {"p1": {"quantity": 1}}}
    products = {"p1": {"stock": -1}}
    assert validate_stock_availability(carts, "user1", products) == ["p1"]


def test_empty_user_cart():
    carts = {"user1": {}}
    products = {"p1": {"stock": 5}}
    assert validate_stock_availability(carts, "user1", products) == []


def test_user_not_in_carts():
    carts = {"other_user": {"p1": {"quantity": 10}}}
    products = {"p1": {"stock": 1}}
    assert validate_stock_availability(carts, "user1", products) == []


def test_empty_carts_dict():
    products = {"p1": {"stock": 5}}
    assert validate_stock_availability({}, "user1", products) == []


def test_empty_products_dict_with_nonempty_cart():
    carts = {
        "user1": {
            "p1": {"quantity": 1},
            "p2": {"quantity": 2},
        }
    }
    assert validate_stock_availability(carts, "user1", {}) == ["p1", "p2"]


def test_multiple_users_only_checks_target_user():
    carts = {
        "user1": {"p1": {"quantity": 1}},
        "user2": {"p2": {"quantity": 100}},
    }
    products = {
        "p1": {"stock": 5},
        "p2": {"stock": 1},
    }
    assert validate_stock_availability(carts, "user1", products) == []


def test_none_products_with_nonempty_cart_raises_type_error():
    carts = {"user1": {"p1": {"quantity": 1}}}
    with pytest.raises(TypeError):
        validate_stock_availability(carts, "user1", None)


def test_missing_stock_key_raises_key_error():
    carts = {"user1": {"p1": {"quantity": 1}}}
    products = {"p1": {}}
    with pytest.raises(KeyError):
        validate_stock_availability(carts, "user1", products)


def test_missing_quantity_key_raises_key_error():
    carts = {"user1": {"p1": {}}}
    products = {"p1": {"stock": 5}}
    with pytest.raises(KeyError):
        validate_stock_availability(carts, "user1", products)


def test_non_numeric_stock_raises_type_error():
    carts = {"user1": {"p1": {"quantity": 1}}}
    products = {"p1": {"stock": "5"}}
    with pytest.raises(TypeError):
        validate_stock_availability(carts, "user1", products)


def test_non_numeric_quantity_raises_type_error():
    carts = {"user1": {"p1": {"quantity": "1"}}}
    products = {"p1": {"stock": 5}}
    with pytest.raises(TypeError):
        validate_stock_availability(carts, "user1", products)


def test_none_product_entry_raises_type_error():
    carts = {"user1": {"p1": {"quantity": 1}}}
    products = {"p1": None}
    with pytest.raises(TypeError):
        validate_stock_availability(carts, "user1", products)


def test_none_carts_raises_error():
    products = {"p1": {"stock": 5}}
    with pytest.raises((AttributeError, TypeError)):
        validate_stock_availability(None, "user1", products)
