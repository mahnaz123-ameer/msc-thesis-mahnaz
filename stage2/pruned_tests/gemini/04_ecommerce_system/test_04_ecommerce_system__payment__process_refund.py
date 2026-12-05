import pytest
from payment import process_refund


def test_full_refund_success():
    payments = {
        "p1": {"status": "completed", "amount": 100}
    }
    success, message = process_refund(payments, "p1", 100, reason="Customer request")

    assert success is True
    assert message == "Refund of 100 processed"
    assert payments["p1"]["status"] == "refunded"
    assert payments["p1"]["refund"] == 100
    assert payments["p1"]["refund_reason"] == "Customer request"


def test_partial_refund_success():
    payments = {
        "p1": {"status": "completed", "amount": 100}
    }
    success, message = process_refund(payments, "p1", 40, reason="Partial return")

    assert success is True
    assert message == "Refund of 40 processed"
    assert payments["p1"]["status"] == "refunded"
    assert payments["p1"]["refund"] == 40
    assert payments["p1"]["refund_reason"] == "Partial return"


def test_refund_default_reason():
    payments = {
        "p1": {"status": "completed", "amount": 50}
    }
    success, message = process_refund(payments, "p1", 25)

    assert success is True
    assert message == "Refund of 25 processed"
    assert payments["p1"]["refund_reason"] == ""


def test_refund_float_amounts():
    payments = {
        "p1": {"status": "completed", "amount": 99.99}
    }
    success, message = process_refund(payments, "p1", 49.50, reason="Damaged item")

    assert success is True
    assert message == "Refund of 49.5 processed"
    assert payments["p1"]["refund"] == 49.50
    assert payments["p1"]["status"] == "refunded"


def test_refund_small_positive_amount():
    payments = {
        "p1": {"status": "completed", "amount": 10.0}
    }
    success, message = process_refund(payments, "p1", 0.01)

    assert success is True
    assert message == "Refund of 0.01 processed"
    assert payments["p1"]["refund"] == 0.01


def test_refund_does_not_modify_other_payments():
    payments = {
        "p1": {"status": "completed", "amount": 100},
        "p2": {"status": "completed", "amount": 200},
    }
    process_refund(payments, "p1", 50, reason="Test")

    assert payments["p2"] == {"status": "completed", "amount": 200}


def test_refund_preserves_extra_payment_fields():
    payments = {
        "p1": {"status": "completed", "amount": 100, "currency": "USD", "user_id": 42}
    }
    success, _ = process_refund(payments, "p1", 100)

    assert success is True
    assert payments["p1"]["currency"] == "USD"
    assert payments["p1"]["user_id"] == 42


def test_payment_not_found_empty_dict():
    payments = {}
    success, message = process_refund(payments, "p1", 50)

    assert success is False
    assert message == "Payment not found"


def test_payment_not_found_non_empty_dict():
    payments = {
        "p1": {"status": "completed", "amount": 100}
    }
    success, message = process_refund(payments, "p2", 50)

    assert success is False
    assert message == "Payment not found"
    assert payments["p1"]["status"] == "completed"


@pytest.mark.parametrize("status", ["pending", "failed", "cancelled", "refunded", ""])
def test_non_completed_payment_cannot_be_refunded(status):
    payments = {
        "p1": {"status": status, "amount": 100}
    }
    success, message = process_refund(payments, "p1", 50)

    assert success is False
    assert message == "Can only refund completed payments"
    assert payments["p1"]["status"] == status
    assert "refund" not in payments["p1"]


def test_double_refund_rejected():
    payments = {
        "p1": {"status": "completed", "amount": 100}
    }
    first_success, _ = process_refund(payments, "p1", 50)
    second_success, second_message = process_refund(payments, "p1", 50)

    assert first_success is True
    assert second_success is False
    assert second_message == "Can only refund completed payments"


@pytest.mark.parametrize("invalid_amount", [0, 0.0, -1, -0.01, 100.01, 500])
def test_invalid_refund_amount(invalid_amount):
    payments = {
        "p1": {"status": "completed", "amount": 100}
    }
    success, message = process_refund(payments, "p1", invalid_amount)

    assert success is False
    assert message == "Invalid refund amount"
    assert payments["p1"]["status"] == "completed"
    assert "refund" not in payments["p1"]


def test_integer_payment_id_supported():
    payments = {
        123: {"status": "completed", "amount": 75}
    }
    success, message = process_refund(payments, 123, 75)

    assert success is True
    assert message == "Refund of 75 processed"
    assert payments[123]["status"] == "refunded"


def test_none_payments_raises_type_error():
    with pytest.raises(TypeError):
        process_refund(None, "p1", 50)


def test_unhashable_payment_id_raises_type_error():
    payments = {
        "p1": {"status": "completed", "amount": 100}
    }
    with pytest.raises(TypeError):
        process_refund(payments, ["p1"], 50)


@pytest.mark.parametrize("bad_refund_amount", [None, "50", [10]])
def test_non_numeric_refund_amount_raises_type_error(bad_refund_amount):
    payments = {
        "p1": {"status": "completed", "amount": 100}
    }
    with pytest.raises(TypeError):
        process_refund(payments, "p1", bad_refund_amount)


def test_missing_status_key_raises_key_error():
    payments = {
        "p1": {"amount": 100}
    }
    with pytest.raises(KeyError):
        process_refund(payments, "p1", 50)


def test_missing_amount_key_raises_key_error():
    payments = {
        "p1": {"status": "completed"}
    }
    with pytest.raises(KeyError):
        process_refund(payments, "p1", 50)
