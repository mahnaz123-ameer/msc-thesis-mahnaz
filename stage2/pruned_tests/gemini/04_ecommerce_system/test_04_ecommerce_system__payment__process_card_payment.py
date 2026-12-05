import pytest

from payment import process_card_payment


def test_process_card_payment_success_string_card():
    payments = {}
    ok, msg = process_card_payment(payments, "pay_1", "ord_1", 100, "1234")

    assert ok is True
    assert msg == "Card payment successful"
    assert payments == {
        "pay_1": {
            "order_id": "ord_1",
            "amount": 100,
            "method": "card",
            "status": "completed",
            "card_last4": "1234",
        }
    }


def test_process_card_payment_success_float_amount_and_int_card():
    payments = {}
    ok, msg = process_card_payment(payments, "pay_2", "ord_2", 49.99, 4242)

    assert ok is True
    assert msg == "Card payment successful"
    assert payments["pay_2"] == {
        "order_id": "ord_2",
        "amount": 49.99,
        "method": "card",
        "status": "completed",
        "card_last4": 4242,
    }


def test_process_card_payment_preserves_existing_payments():
    existing = {
        "order_id": "ord_0",
        "amount": 20,
        "method": "card",
        "status": "completed",
        "card_last4": "0000",
    }
    payments = {"pay_0": existing.copy()}

    ok, msg = process_card_payment(payments, "pay_1", "ord_1", 50, "9876")

    assert ok is True
    assert msg == "Card payment successful"
    assert payments["pay_0"] == existing
    assert "pay_1" in payments


def test_process_card_payment_small_positive_amount():
    payments = {}
    ok, msg = process_card_payment(payments, "pay_small", "ord_small", 0.01, "0123")

    assert ok is True
    assert msg == "Card payment successful"
    assert payments["pay_small"]["amount"] == 0.01
    assert payments["pay_small"]["card_last4"] == "0123"


def test_process_card_payment_duplicate_payment_id():
    original = {
        "order_id": "ord_1",
        "amount": 75,
        "method": "card",
        "status": "completed",
        "card_last4": "1111",
    }
    payments = {"pay_1": original.copy()}

    ok, msg = process_card_payment(payments, "pay_1", "ord_2", 200, "2222")

    assert ok is False
    assert msg == "Payment ID already exists"
    assert payments == {"pay_1": original}


@pytest.mark.parametrize("amount", [0, 0.0, -1, -0.01, -999.99])
def test_process_card_payment_invalid_amount(amount):
    payments = {}
    ok, msg = process_card_payment(payments, "pay_bad_amt", "ord_1", amount, "1234")

    assert ok is False
    assert msg == "Invalid amount"
    assert payments == {}


@pytest.mark.parametrize("card_last4", ["", "1", "123", "12345", 123, 12345])
def test_process_card_payment_invalid_card_digits(card_last4):
    payments = {}
    ok, msg = process_card_payment(payments, "pay_bad_card", "ord_1", 50, card_last4)

    assert ok is False
    assert msg == "Invalid card digits"
    assert payments == {}


def test_process_card_payment_duplicate_id_checked_before_amount_and_card():
    payments = {"pay_1": {"order_id": "ord_1", "amount": 10}}
    ok, msg = process_card_payment(payments, "pay_1", "ord_2", -5, "12")

    assert ok is False
    assert msg == "Payment ID already exists"


def test_process_card_payment_invalid_amount_checked_before_card():
    payments = {}
    ok, msg = process_card_payment(payments, "pay_new", "ord_2", 0, "12")

    assert ok is False
    assert msg == "Invalid amount"
    assert payments == {}


def test_process_card_payment_invalid_types_raise_type_error():
    with pytest.raises(TypeError):
        process_card_payment({}, "pay_1", "ord_1", None, "1234")

    with pytest.raises(TypeError):
        process_card_payment(None, "pay_1", "ord_1", 10, "1234")
