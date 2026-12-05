import pytest

from payment import get_payment_by_order


def test_get_payment_by_order_single_match():
    payments = {
        "pay_1": {"order_id": "ord_100", "amount": 49.99, "status": "completed"},
    }
    pid, payment = get_payment_by_order(payments, "ord_100")
    assert pid == "pay_1"
    assert payment == {"order_id": "ord_100", "amount": 49.99, "status": "completed"}


def test_get_payment_by_order_multiple_payments_first_match():
    payments = {
        "pay_1": {"order_id": "ord_1", "amount": 10.0},
        "pay_2": {"order_id": "ord_2", "amount": 20.0},
        "pay_3": {"order_id": "ord_3", "amount": 30.0},
    }
    pid, payment = get_payment_by_order(payments, "ord_1")
    assert pid == "pay_1"
    assert payment == {"order_id": "ord_1", "amount": 10.0}


def test_get_payment_by_order_multiple_payments_middle_match():
    payments = {
        "pay_1": {"order_id": "ord_1", "amount": 10.0},
        "pay_2": {"order_id": "ord_2", "amount": 20.0},
        "pay_3": {"order_id": "ord_3", "amount": 30.0},
    }
    pid, payment = get_payment_by_order(payments, "ord_2")
    assert pid == "pay_2"
    assert payment == {"order_id": "ord_2", "amount": 20.0}


def test_get_payment_by_order_multiple_payments_last_match():
    payments = {
        "pay_1": {"order_id": "ord_1", "amount": 10.0},
        "pay_2": {"order_id": "ord_2", "amount": 20.0},
        "pay_3": {"order_id": "ord_3", "amount": 30.0},
    }
    pid, payment = get_payment_by_order(payments, "ord_3")
    assert pid == "pay_3"
    assert payment == {"order_id": "ord_3", "amount": 30.0}


def test_get_payment_by_order_integer_order_id():
    payments = {
        1: {"order_id": 101, "amount": 15.5},
        2: {"order_id": 102, "amount": 25.5},
    }
    pid, payment = get_payment_by_order(payments, 102)
    assert pid == 2
    assert payment == {"order_id": 102, "amount": 25.5}


def test_get_payment_by_order_returns_same_dict_reference():
    record = {"order_id": "ord_42", "amount": 99.0}
    payments = {"pay_42": record}
    pid, payment = get_payment_by_order(payments, "ord_42")
    assert pid == "pay_42"
    assert payment is record


def test_get_payment_by_order_empty_payments():
    pid, payment = get_payment_by_order({}, "ord_100")
    assert pid is None
    assert payment is None


def test_get_payment_by_order_not_found():
    payments = {
        "pay_1": {"order_id": "ord_1", "amount": 10.0},
        "pay_2": {"order_id": "ord_2", "amount": 20.0},
    }
    pid, payment = get_payment_by_order(payments, "ord_999")
    assert pid is None
    assert payment is None


def test_get_payment_by_order_duplicate_order_ids_returns_first():
    payments = {
        "pay_1": {"order_id": "ord_dup", "status": "failed"},
        "pay_2": {"order_id": "ord_dup", "status": "completed"},
    }
    pid, payment = get_payment_by_order(payments, "ord_dup")
    assert pid == "pay_1"
    assert payment == {"order_id": "ord_dup", "status": "failed"}


def test_get_payment_by_order_none_order_id_not_present():
    payments = {
        "pay_1": {"order_id": "ord_1", "amount": 10.0},
    }
    pid, payment = get_payment_by_order(payments, None)
    assert pid is None
    assert payment is None


def test_get_payment_by_order_none_order_id_present():
    payments = {
        "pay_1": {"order_id": None, "amount": 0.0},
    }
    pid, payment = get_payment_by_order(payments, None)
    assert pid == "pay_1"
    assert payment == {"order_id": None, "amount": 0.0}


def test_get_payment_by_order_empty_string_order_id():
    payments = {
        "pay_1": {"order_id": "", "amount": 5.0},
    }
    pid, payment = get_payment_by_order(payments, "")
    assert pid == "pay_1"
    assert payment == {"order_id": "", "amount": 5.0}


def test_get_payment_by_order_type_mismatch_str_vs_int():
    payments = {
        "pay_1": {"order_id": 100, "amount": 50.0},
    }
    pid, payment = get_payment_by_order(payments, "100")
    assert pid is None
    assert payment is None


def test_get_payment_by_order_none_payments_raises_attribute_error():
    with pytest.raises(AttributeError):
        get_payment_by_order(None, "ord_1")


def test_get_payment_by_order_list_payments_raises_attribute_error():
    with pytest.raises(AttributeError):
        get_payment_by_order([{"order_id": "ord_1"}], "ord_1")


def test_get_payment_by_order_missing_order_id_key_raises_key_error():
    payments = {
        "pay_1": {"amount": 25.0},
    }
    with pytest.raises(KeyError):
        get_payment_by_order(payments, "ord_1")


def test_get_payment_by_order_non_subscriptable_payment_raises_type_error():
    payments = {
        "pay_1": None,
    }
    with pytest.raises(TypeError):
        get_payment_by_order(payments, "ord_1")


def test_get_payment_by_order_list_payment_record_raises_type_error():
    payments = {
        "pay_1": ["ord_1", 25.0],
    }
    with pytest.raises(TypeError):
        get_payment_by_order(payments, "ord_1")
