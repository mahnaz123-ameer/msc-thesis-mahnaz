import pytest
from payment import process_card_payment


def test_successful_payment():
    payments = {}
    assert process_card_payment(payments, "pay1", "o1", 1500, "4242") == (True, "Card payment successful")
    assert payments["pay1"] == {
        "order_id": "o1",
        "amount": 1500,
        "method": "card",
        "status": "completed",
        "card_last4": "4242",
    }


def test_integer_last4():
    payments = {}
    assert process_card_payment(payments, "pay1", "o1", 10, 1234)[0] is True


def test_integer_last4_with_leading_zero_fails():
    assert process_card_payment({}, "pay1", "o1", 10, 123) == (False, "Invalid card digits")


def test_string_last4_with_leading_zero_ok():
    assert process_card_payment({}, "pay1", "o1", 10, "0123")[0] is True


def test_duplicate_payment_id():
    payments = {"pay1": {"x": 1}}
    assert process_card_payment(payments, "pay1", "o1", 10, "4242") == (False, "Payment ID already exists")
    assert payments["pay1"] == {"x": 1}


def test_zero_amount():
    payments = {}
    assert process_card_payment(payments, "pay1", "o1", 0, "4242") == (False, "Invalid amount")
    assert payments == {}


def test_negative_amount():
    assert process_card_payment({}, "pay1", "o1", -0.01, "4242") == (False, "Invalid amount")


def test_too_few_digits():
    assert process_card_payment({}, "pay1", "o1", 10, "424") == (False, "Invalid card digits")


def test_too_many_digits():
    assert process_card_payment({}, "pay1", "o1", 10, "42424") == (False, "Invalid card digits")


def test_empty_digits():
    payments = {}
    assert process_card_payment(payments, "pay1", "o1", 10, "") == (False, "Invalid card digits")
    assert payments == {}


def test_non_numeric_amount_raises():
    with pytest.raises(TypeError):
        process_card_payment({}, "pay1", "o1", None, "4242")
