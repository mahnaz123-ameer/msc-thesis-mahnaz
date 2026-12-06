import pytest
from payment import is_payment_complete


def test_payment_complete_normal():
    """Test when the payment exists and the status is 'completed'."""
    payments = {
        "pay_123": {"status": "completed", "amount": 100},
        "pay_456": {"status": "pending", "amount": 50},
    }
    assert is_payment_complete(payments, "pay_123") is True


def test_payment_not_complete_pending():
    """Test when the payment exists but the status is not 'completed'."""
    payments = {
        "pay_123": {"status": "completed", "amount": 100},
        "pay_456": {"status": "pending", "amount": 50},
    }
    assert is_payment_complete(payments, "pay_456") is False


def test_payment_not_complete_failed():
    """Test when the payment exists but the status is 'failed'."""
    payments = {
        "pay_789": {"status": "failed", "amount": 200}
    }
    assert is_payment_complete(payments, "pay_789") is False


def test_payment_id_not_found():
    """Test when the payment_id does not exist in the payments dictionary."""
    payments = {
        "pay_123": {"status": "completed", "amount": 100}
    }
    assert is_payment_complete(payments, "pay_999") is False


def test_empty_payments_dict():
    """Test with an empty payments dictionary."""
    payments = {}
    assert is_payment_complete(payments, "pay_123") is False


def test_missing_status_key():
    """Test when the payment record exists but lacks the 'status' key."""
    payments = {
        "pay_123": {"amount": 100}
    }
    with pytest.raises(KeyError):
        is_payment_complete(payments, "pay_123")


def test_invalid_payment_id_type():
    """Test when the payment_id is of an invalid type (e.g., None or int instead of str)."""
    payments = {
        "pay_123": {"status": "completed", "amount": 100}
    }
    assert is_payment_complete(payments, None) is False
    assert is_payment_complete(payments, 123) is False
