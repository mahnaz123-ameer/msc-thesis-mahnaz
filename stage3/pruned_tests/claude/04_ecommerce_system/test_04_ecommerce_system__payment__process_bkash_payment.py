import pytest
from payment import process_bkash_payment


def test_successful_payment():
    payments = {}
    assert process_bkash_payment(payments, "pay1", "o1", 500, "01712345678") == (True, "bKash payment successful")
    assert payments["pay1"] == {
        "order_id": "o1",
        "amount": 500,
        "method": "bkash",
        "status": "completed",
        "phone": "01712345678",
    }


def test_integer_phone_with_11_digits():
    payments = {}
    assert process_bkash_payment(payments, "pay1", "o1", 10, 12345678901)[0] is True
    assert payments["pay1"]["phone"] == 12345678901


def test_duplicate_payment_id():
    payments = {"pay1": {"status": "completed"}}
    assert process_bkash_payment(payments, "pay1", "o1", 10, "01712345678") == (False, "Payment ID already exists")
    assert payments["pay1"] == {"status": "completed"}


def test_zero_amount():
    payments = {}
    assert process_bkash_payment(payments, "pay1", "o1", 0, "01712345678") == (False, "Invalid amount")
    assert payments == {}


def test_negative_amount():
    assert process_bkash_payment({}, "pay1", "o1", -10, "01712345678") == (False, "Invalid amount")


def test_phone_too_short():
    payments = {}
    assert process_bkash_payment(payments, "pay1", "o1", 10, "0171234567") == (False, "Invalid bKash number")
    assert payments == {}


def test_phone_too_long():
    assert process_bkash_payment({}, "pay1", "o1", 10, "017123456789") == (False, "Invalid bKash number")


def test_empty_phone():
    assert process_bkash_payment({}, "pay1", "o1", 10, "") == (False, "Invalid bKash number")


def test_integer_phone_leading_zero_lost():
    # 01712345678 as int has only 10 digits
    assert process_bkash_payment({}, "pay1", "o1", 10, 1712345678) == (False, "Invalid bKash number")


def test_duplicate_checked_first():
    payments = {"pay1": {}}
    assert process_bkash_payment(payments, "pay1", "o1", -1, "1") == (False, "Payment ID already exists")


def test_amount_checked_before_phone():
    assert process_bkash_payment({}, "pay1", "o1", 0, "1") == (False, "Invalid amount")


def test_non_numeric_amount_raises():
    with pytest.raises(TypeError):
        process_bkash_payment({}, "pay1", "o1", "100", "01712345678")
