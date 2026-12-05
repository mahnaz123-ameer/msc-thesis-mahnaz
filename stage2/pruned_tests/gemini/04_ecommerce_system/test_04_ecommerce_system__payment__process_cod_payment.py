import pytest
from payment import process_cod_payment


def test_process_cod_payment_success_empty_dict():
    payments = {}
    ok, msg = process_cod_payment(payments, "pay_1", "ord_1", 150)

    assert ok is True
    assert msg == "COD registered"
    assert payments == {
        "pay_1": {
            "order_id": "ord_1",
            "amount": 150,
            "method": "cod",
            "status": "pending",
        }
    }


def test_process_cod_payment_success_preserves_existing_payments():
    existing = {
        "order_id": "ord_0",
        "amount": 50,
        "method": "card",
        "status": "completed",
    }
    payments = {"pay_0": dict(existing)}

    ok, msg = process_cod_payment(payments, "pay_2", "ord_2", 75.50)

    assert ok is True
    assert msg == "COD registered"
    assert payments["pay_0"] == existing
    assert payments["pay_2"] == {
        "order_id": "ord_2",
        "amount": 75.50,
        "method": "cod",
        "status": "pending",
    }


def test_process_cod_payment_multiple_payments_same_order_id():
    payments = {}
    ok1, _ = process_cod_payment(payments, "pay_1", "ord_1", 40)
    ok2, _ = process_cod_payment(payments, "pay_2", "ord_1", 60)

    assert ok1 is True
    assert ok2 is True
    assert len(payments) == 2
    assert payments["pay_1"]["order_id"] == "ord_1"
    assert payments["pay_2"]["order_id"] == "ord_1"


def test_process_cod_payment_small_positive_amount():
    payments = {}
    ok, msg = process_cod_payment(payments, "pay_small", "ord_small", 0.01)

    assert ok is True
    assert msg == "COD registered"
    assert payments["pay_small"]["amount"] == 0.01


def test_process_cod_payment_large_amount():
    payments = {}
    ok, msg = process_cod_payment(payments, "pay_large", "ord_large", 1_000_000_000)

    assert ok is True
    assert msg == "COD registered"
    assert payments["pay_large"]["amount"] == 1_000_000_000


def test_process_cod_payment_integer_ids():
    payments = {}
    ok, msg = process_cod_payment(payments, 101, 202, 25)

    assert ok is True
    assert msg == "COD registered"
    assert payments[101] == {
        "order_id": 202,
        "amount": 25,
        "method": "cod",
        "status": "pending",
    }


def test_process_cod_payment_zero_amount():
    payments = {}
    ok, msg = process_cod_payment(payments, "pay_zero", "ord_1", 0)

    assert ok is False
    assert msg == "Invalid amount"
    assert payments == {}


def test_process_cod_payment_negative_zero_amount():
    payments = {}
    ok, msg = process_cod_payment(payments, "pay_neg_zero", "ord_1", -0.0)

    assert ok is False
    assert msg == "Invalid amount"
    assert payments == {}


def test_process_cod_payment_negative_integer_amount():
    payments = {}
    ok, msg = process_cod_payment(payments, "pay_neg", "ord_1", -100)

    assert ok is False
    assert msg == "Invalid amount"
    assert payments == {}


def test_process_cod_payment_negative_float_amount():
    payments = {}
    ok, msg = process_cod_payment(payments, "pay_neg_float", "ord_1", -0.01)

    assert ok is False
    assert msg == "Invalid amount"
    assert payments == {}


def test_process_cod_payment_duplicate_payment_id():
    original = {
        "order_id": "ord_1",
        "amount": 99,
        "method": "cod",
        "status": "pending",
    }
    payments = {"pay_dup": dict(original)}

    ok, msg = process_cod_payment(payments, "pay_dup", "ord_2", 200)

    assert ok is False
    assert msg == "Payment ID already exists"
    assert payments["pay_dup"] == original


def test_process_cod_payment_duplicate_id_checked_before_invalid_amount():
    original = {
        "order_id": "ord_1",
        "amount": 50,
        "method": "cod",
        "status": "pending",
    }
    payments = {"pay_dup": dict(original)}

    ok, msg = process_cod_payment(payments, "pay_dup", "ord_2", -10)

    assert ok is False
    assert msg == "Payment ID already exists"
    assert payments["pay_dup"] == original


@pytest.mark.parametrize("invalid_amount", [None, "100", [10]])
def test_process_cod_payment_non_numeric_amount_raises_type_error(invalid_amount):
    payments = {}
    with pytest.raises(TypeError):
        process_cod_payment(payments, "pay_bad", "ord_1", invalid_amount)


def test_process_cod_payment_none_payments_raises_type_error():
    with pytest.raises(TypeError):
        process_cod_payment(None, "pay_1", "ord_1", 10)


def test_process_cod_payment_unhashable_payment_id_raises_type_error():
    payments = {}
    with pytest.raises(TypeError):
        process_cod_payment(payments, ["unhashable"], "ord_1", 10)
