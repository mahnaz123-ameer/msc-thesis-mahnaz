import pytest
from order import count_orders_by_payment_method


def test_count_multiple_methods():
    orders = {
        "o1": {"payment_method": "card"},
        "o2": {"payment_method": "cod"},
        "o3": {"payment_method": "card"},
        "o4": {"payment_method": "bkash"},
    }
    assert count_orders_by_payment_method(orders) == {"card": 2, "cod": 1, "bkash": 1}


def test_count_single_order():
    assert count_orders_by_payment_method({"o1": {"payment_method": "cod"}}) == {"cod": 1}


def test_count_all_same_method():
    orders = {f"o{i}": {"payment_method": "card"} for i in range(5)}
    assert count_orders_by_payment_method(orders) == {"card": 5}


def test_count_empty_orders():
    assert count_orders_by_payment_method({}) == {}


def test_count_methods_are_case_sensitive():
    orders = {"o1": {"payment_method": "Card"}, "o2": {"payment_method": "card"}}
    assert count_orders_by_payment_method(orders) == {"Card": 1, "card": 1}


def test_count_ignores_other_fields():
    orders = {"o1": {"payment_method": "cod", "status": "delivered", "total": 10}}
    assert count_orders_by_payment_method(orders) == {"cod": 1}


def test_count_does_not_modify_orders():
    orders = {"o1": {"payment_method": "cod"}}
    count_orders_by_payment_method(orders)
    assert orders == {"o1": {"payment_method": "cod"}}


def test_count_missing_payment_method_raises():
    with pytest.raises(KeyError):
        count_orders_by_payment_method({"o1": {"status": "pending"}})


def test_count_none_orders_raises():
    with pytest.raises(AttributeError):
        count_orders_by_payment_method(None)


def test_count_list_orders_raises():
    with pytest.raises(AttributeError):
        count_orders_by_payment_method([{"payment_method": "cod"}])
