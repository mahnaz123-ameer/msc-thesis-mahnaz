import pytest
from payment import get_payment_by_order


def test_finds_payment():
    payments = {
        "pay1": {"order_id": "o1", "amount": 10},
        "pay2": {"order_id": "o2", "amount": 20},
    }
    pid, payment = get_payment_by_order(payments, "o2")
    assert pid == "pay2"
    assert payment is payments["pay2"]


def test_not_found_returns_none_pair():
    payments = {"pay1": {"order_id": "o1"}}
    assert get_payment_by_order(payments, "o9") == (None, None)


def test_empty_payments():
    assert get_payment_by_order({}, "o1") == (None, None)


def test_returns_first_match_in_insertion_order():
    payments = {
        "pay1": {"order_id": "o1", "amount": 10},
        "pay2": {"order_id": "o1", "amount": 99},
    }
    assert get_payment_by_order(payments, "o1")[0] == "pay1"


def test_order_id_type_sensitive():
    payments = {"pay1": {"order_id": 1}}
    assert get_payment_by_order(payments, "1") == (None, None)
    assert get_payment_by_order(payments, 1)[0] == "pay1"


def test_missing_order_id_key_raises():
    with pytest.raises(KeyError):
        get_payment_by_order({"pay1": {"amount": 5}}, "o1")
