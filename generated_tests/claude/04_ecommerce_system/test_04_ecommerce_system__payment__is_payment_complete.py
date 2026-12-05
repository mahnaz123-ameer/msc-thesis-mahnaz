import pytest
from payment import is_payment_complete


def test_completed_payment():
    assert is_payment_complete({"pay1": {"status": "completed"}}, "pay1") is True


@pytest.mark.parametrize("status", ["pending", "failed", "refunded", "processing"])
def test_non_completed_statuses(status):
    assert is_payment_complete({"pay1": {"status": status}}, "pay1") is False


def test_missing_payment_returns_false():
    assert is_payment_complete({"pay1": {"status": "completed"}}, "pay2") is False


def test_empty_payments_returns_false():
    assert is_payment_complete({}, "pay1") is False


def test_status_case_sensitive():
    assert is_payment_complete({"pay1": {"status": "COMPLETED"}}, "pay1") is False


def test_status_complete_without_d_is_false():
    assert is_payment_complete({"pay1": {"status": "complete"}}, "pay1") is False


def test_missing_status_raises():
    with pytest.raises(KeyError):
        is_payment_complete({"pay1": {}}, "pay1")


def test_none_payments_raises():
    with pytest.raises(TypeError):
        is_payment_complete(None, "pay1")
