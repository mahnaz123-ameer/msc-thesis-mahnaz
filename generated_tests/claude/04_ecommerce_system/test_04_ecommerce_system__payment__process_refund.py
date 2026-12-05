import pytest
from payment import process_refund


def completed(amount=1000):
    return {"pay1": {"amount": amount, "status": "completed"}}


def test_full_refund():
    payments = completed()
    assert process_refund(payments, "pay1", 1000, "Defective") == (True, "Refund of 1000 processed")
    assert payments["pay1"]["refund"] == 1000
    assert payments["pay1"]["refund_reason"] == "Defective"
    assert payments["pay1"]["status"] == "refunded"


def test_partial_refund():
    payments = completed()
    assert process_refund(payments, "pay1", 250.5) == (True, "Refund of 250.5 processed")
    assert payments["pay1"]["refund"] == 250.5


def test_default_reason_empty():
    payments = completed()
    process_refund(payments, "pay1", 10)
    assert payments["pay1"]["refund_reason"] == ""


def test_payment_not_found():
    assert process_refund({}, "pay1", 10) == (False, "Payment not found")


@pytest.mark.parametrize("status", ["pending", "failed", "refunded"])
def test_non_completed_rejected(status):
    payments = {"pay1": {"amount": 100, "status": status}}
    assert process_refund(payments, "pay1", 10) == (False, "Can only refund completed payments")
    assert "refund" not in payments["pay1"]


def test_double_refund_rejected():
    payments = completed()
    process_refund(payments, "pay1", 100)
    assert process_refund(payments, "pay1", 100) == (False, "Can only refund completed payments")


def test_zero_refund_invalid():
    payments = completed()
    assert process_refund(payments, "pay1", 0) == (False, "Invalid refund amount")
    assert payments["pay1"]["status"] == "completed"


def test_negative_refund_invalid():
    assert process_refund(completed(), "pay1", -5) == (False, "Invalid refund amount")


def test_refund_exceeding_amount_invalid():
    payments = completed(100)
    assert process_refund(payments, "pay1", 100.01) == (False, "Invalid refund amount")
    assert payments["pay1"]["status"] == "completed"


def test_non_numeric_refund_raises():
    with pytest.raises(TypeError):
        process_refund(completed(), "pay1", "10")
