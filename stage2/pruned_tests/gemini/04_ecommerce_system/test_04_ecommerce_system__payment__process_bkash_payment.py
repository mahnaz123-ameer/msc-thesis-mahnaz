import pytest
from payment import process_bkash_payment


def test_process_bkash_payment_success():
    payments = {}
    success, message = process_bkash_payment(
        payments, "PAY001", "ORD001", 500, "01712345678"
    )

    assert success is True
    assert message == "bKash payment successful"
    assert payments == {
        "PAY001": {
            "order_id": "ORD001",
            "amount": 500,
            "method": "bkash",
            "status": "completed",
            "phone": "01712345678",
        }
    }


def test_process_bkash_payment_preserves_existing_payments():
    existing_entry = {
        "order_id": "ORD000",
        "amount": 250,
        "method": "bkash",
        "status": "completed",
        "phone": "01812345678",
    }
    payments = {"PAY000": existing_entry}

    success, message = process_bkash_payment(
        payments, "PAY001", "ORD001", 100.50, "01912345678"
    )

    assert success is True
    assert message == "bKash payment successful"
    assert payments["PAY000"] == existing_entry
    assert payments["PAY001"] == {
        "order_id": "ORD001",
        "amount": 100.50,
        "method": "bkash",
        "status": "completed",
        "phone": "01912345678",
    }


def test_process_bkash_payment_small_positive_float_amount():
    payments = {}
    success, message = process_bkash_payment(
        payments, "PAY002", "ORD002", 0.01, "01712345678"
    )

    assert (success, message) == (True, "bKash payment successful")
    assert payments["PAY002"]["amount"] == 0.01


def test_process_bkash_payment_11_digit_int_phone():
    payments = {}
    success, message = process_bkash_payment(
        payments, "PAY003", "ORD003", 100, 17123456789
    )

    assert (success, message) == (True, "bKash payment successful")
    assert payments["PAY003"]["phone"] == 17123456789


def test_process_bkash_payment_duplicate_payment_id():
    original = {
        "order_id": "ORD001",
        "amount": 500,
        "method": "bkash",
        "status": "completed",
        "phone": "01712345678",
    }
    payments = {"PAY001": original.copy()}

    success, message = process_bkash_payment(
        payments, "PAY001", "ORD999", 999, "01812345678"
    )

    assert (success, message) == (False, "Payment ID already exists")
    assert payments["PAY001"] == original


def test_process_bkash_payment_duplicate_id_takes_precedence_over_other_errors():
    payments = {"PAY001": {"order_id": "ORD001"}}

    success, message = process_bkash_payment(
        payments, "PAY001", "ORD002", -50, "123"
    )

    assert (success, message) == (False, "Payment ID already exists")


@pytest.mark.parametrize("invalid_amount", [0, -1, -0.01, -1000])
def test_process_bkash_payment_non_positive_amount(invalid_amount):
    payments = {}
    success, message = process_bkash_payment(
        payments, "PAY004", "ORD004", invalid_amount, "01712345678"
    )

    assert (success, message) == (False, "Invalid amount")
    assert payments == {}


def test_process_bkash_payment_invalid_amount_takes_precedence_over_invalid_phone():
    payments = {}
    success, message = process_bkash_payment(
        payments, "PAY005", "ORD005", 0, "12345"
    )

    assert (success, message) == (False, "Invalid amount")
    assert payments == {}


@pytest.mark.parametrize(
    "invalid_phone",
    [
        "",
        "0171234567",
        "017123456789",
        1712345678,
        None,
    ],
)
def test_process_bkash_payment_invalid_phone_length(invalid_phone):
    payments = {}
    success, message = process_bkash_payment(
        payments, "PAY006", "ORD006", 200, invalid_phone
    )

    assert (success, message) == (False, "Invalid bKash number")
    assert payments == {}


@pytest.mark.parametrize("bad_amount", [None, "500"])
def test_process_bkash_payment_non_numeric_amount_raises_type_error(bad_amount):
    payments = {}
    with pytest.raises(TypeError):
        process_bkash_payment(
            payments, "PAY007", "ORD007", bad_amount, "01712345678"
        )
