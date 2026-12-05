import pytest
from order import count_orders_by_payment_method


def test_count_orders_normal_case():
    orders = {
        "1": {"payment_method": "credit_card"},
        "2": {"payment_method": "paypal"},
        "3": {"payment_method": "credit_card"},
        "4": {"payment_method": "cash"},
    }
    result = count_orders_by_payment_method(orders)
    expected = {
        "credit_card": 2,
        "paypal": 1,
        "cash": 1,
    }
    assert result == expected


def test_count_orders_empty_input():
    orders = {}
    result = count_orders_by_payment_method(orders)
    assert result == {}


def test_count_orders_single_payment_method():
    orders = {
        "1": {"payment_method": "credit_card"},
        "2": {"payment_method": "credit_card"},
        "3": {"payment_method": "credit_card"},
    }
    result = count_orders_by_payment_method(orders)
    expected = {
        "credit_card": 3,
    }
    assert result == expected


def test_count_orders_various_types():
    orders = {
        101: {"payment_method": "crypto"},
        102: {"payment_method": "paypal"},
    }
    result = count_orders_by_payment_method(orders)
    expected = {
        "crypto": 1,
        "paypal": 1,
    }
    assert result == expected


def test_count_orders_missing_payment_method_key():
    orders = {
        "1": {"other_field": "value"}
    }
    with pytest.raises(KeyError):
        count_orders_by_payment_method(orders)
