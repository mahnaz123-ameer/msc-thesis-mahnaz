import pytest
from payment import get_total_revenue_by_method


def test_single_completed_payment():
    payments = {
        "p1": {"method": "credit_card", "status": "completed", "amount": 49.99}
    }
    assert get_total_revenue_by_method(payments, "credit_card") == 49.99


def test_multiple_completed_payments_same_method():
    payments = {
        "p1": {"method": "paypal", "status": "completed", "amount": 10.00},
        "p2": {"method": "paypal", "status": "completed", "amount": 25.50},
        "p3": {"method": "paypal", "status": "completed", "amount": 14.50},
    }
    assert get_total_revenue_by_method(payments, "paypal") == 50.0


def test_filters_by_method():
    payments = {
        "p1": {"method": "credit_card", "status": "completed", "amount": 100.0},
        "p2": {"method": "paypal", "status": "completed", "amount": 50.0},
        "p3": {"method": "bank_transfer", "status": "completed", "amount": 200.0},
    }
    assert get_total_revenue_by_method(payments, "credit_card") == 100.0


def test_filters_by_completed_status():
    payments = {
        "p1": {"method": "credit_card", "status": "completed", "amount": 30.0},
        "p2": {"method": "credit_card", "status": "pending", "amount": 20.0},
        "p3": {"method": "credit_card", "status": "failed", "amount": 40.0},
        "p4": {"method": "credit_card", "status": "refunded", "amount": 15.0},
    }
    assert get_total_revenue_by_method(payments, "credit_card") == 30.0


def test_floating_point_rounding():
    payments = {
        "p1": {"method": "credit_card", "status": "completed", "amount": 0.1},
        "p2": {"method": "credit_card", "status": "completed", "amount": 0.2},
        "p3": {"method": "credit_card", "status": "completed", "amount": 1.004},
    }
    assert get_total_revenue_by_method(payments, "credit_card") == 1.3


def test_mixed_int_and_float_amounts():
    payments = {
        "p1": {"method": "debit_card", "status": "completed", "amount": 10},
        "p2": {"method": "debit_card", "status": "completed", "amount": 5.55},
    }
    assert get_total_revenue_by_method(payments, "debit_card") == 15.55


def test_empty_payments_dict():
    assert get_total_revenue_by_method({}, "credit_card") == 0


def test_no_matching_method():
    payments = {
        "p1": {"method": "paypal", "status": "completed", "amount": 75.0},
    }
    assert get_total_revenue_by_method(payments, "credit_card") == 0


def test_no_completed_payments_for_method():
    payments = {
        "p1": {"method": "paypal", "status": "pending", "amount": 75.0},
        "p2": {"method": "paypal", "status": "failed", "amount": 25.0},
    }
    assert get_total_revenue_by_method(payments, "paypal") == 0


def test_zero_amount_payment():
    payments = {
        "p1": {"method": "gift_card", "status": "completed", "amount": 0.0},
    }
    assert get_total_revenue_by_method(payments, "gift_card") == 0.0


def test_negative_amount_payment():
    payments = {
        "p1": {"method": "credit_card", "status": "completed", "amount": 50.0},
        "p2": {"method": "credit_card", "status": "completed", "amount": -10.25},
    }
    assert get_total_revenue_by_method(payments, "credit_card") == 39.75


def test_case_sensitive_method_and_status():
    payments = {
        "p1": {"method": "Credit_Card", "status": "completed", "amount": 50.0},
        "p2": {"method": "credit_card", "status": "Completed", "amount": 25.0},
        "p3": {"method": "credit_card", "status": "completed", "amount": 10.0},
    }
    assert get_total_revenue_by_method(payments, "credit_card") == 10.0


def test_extra_fields_in_payment_record():
    payments = {
        "p1": {
            "method": "paypal",
            "status": "completed",
            "amount": 19.99,
            "currency": "USD",
            "customer_id": "c123",
        }
    }
    assert get_total_revenue_by_method(payments, "paypal") == 19.99


def test_none_method_matches_none():
    payments = {
        "p1": {"method": None, "status": "completed", "amount": 12.34},
        "p2": {"method": "paypal", "status": "completed", "amount": 50.0},
    }
    assert get_total_revenue_by_method(payments, None) == 12.34


def test_invalid_payments_none():
    with pytest.raises(AttributeError):
        get_total_revenue_by_method(None, "credit_card")


def test_invalid_payments_list():
    payments = [{"method": "credit_card", "status": "completed", "amount": 10.0}]
    with pytest.raises(AttributeError):
        get_total_revenue_by_method(payments, "credit_card")


def test_invalid_payment_entry_not_subscriptable():
    payments = {"p1": None}
    with pytest.raises(TypeError):
        get_total_revenue_by_method(payments, "credit_card")


def test_missing_method_key():
    payments = {"p1": {"status": "completed", "amount": 10.0}}
    with pytest.raises(KeyError):
        get_total_revenue_by_method(payments, "credit_card")


def test_missing_status_key():
    payments = {"p1": {"method": "credit_card", "amount": 10.0}}
    with pytest.raises(KeyError):
        get_total_revenue_by_method(payments, "credit_card")


def test_missing_amount_key():
    payments = {"p1": {"method": "credit_card", "status": "completed"}}
    with pytest.raises(KeyError):
        get_total_revenue_by_method(payments, "credit_card")


def test_invalid_amount_type():
    payments = {
        "p1": {"method": "credit_card", "status": "completed", "amount": "10.00"}
    }
    with pytest.raises(TypeError):
        get_total_revenue_by_method(payments, "credit_card")
