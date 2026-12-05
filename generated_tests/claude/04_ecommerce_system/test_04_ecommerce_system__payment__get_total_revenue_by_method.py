import pytest
from payment import get_total_revenue_by_method


@pytest.fixture
def payments():
    return {
        "p1": {"amount": 100, "method": "bkash", "status": "completed"},
        "p2": {"amount": 200.5, "method": "bkash", "status": "completed"},
        "p3": {"amount": 300, "method": "bkash", "status": "pending"},
        "p4": {"amount": 400, "method": "card", "status": "completed"},
        "p5": {"amount": 50, "method": "cod", "status": "refunded"},
    }


def test_sums_completed_for_method(payments):
    assert get_total_revenue_by_method(payments, "bkash") == 300.5


def test_other_method(payments):
    assert get_total_revenue_by_method(payments, "card") == 400


def test_method_without_completed_payments(payments):
    assert get_total_revenue_by_method(payments, "cod") == 0


def test_unknown_method(payments):
    assert get_total_revenue_by_method(payments, "nagad") == 0


def test_empty_payments():
    assert get_total_revenue_by_method({}, "card") == 0


def test_rounding():
    payments = {
        "p1": {"amount": 0.1, "method": "card", "status": "completed"},
        "p2": {"amount": 0.2, "method": "card", "status": "completed"},
    }
    assert get_total_revenue_by_method(payments, "card") == 0.3


def test_missing_amount_raises():
    with pytest.raises(KeyError):
        get_total_revenue_by_method({"p1": {"method": "card", "status": "completed"}}, "card")


def test_missing_method_raises():
    with pytest.raises(KeyError):
        get_total_revenue_by_method({"p1": {"amount": 1, "status": "completed"}}, "card")
