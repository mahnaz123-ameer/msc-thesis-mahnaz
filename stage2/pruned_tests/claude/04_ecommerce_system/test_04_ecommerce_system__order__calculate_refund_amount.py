import pytest
from order import calculate_refund_amount


def make_orders():
    return {"o1": {"total": 1000}, "o2": {"total": 59.99}, "o3": {"total": 0}}


def test_refund_default_full():
    assert calculate_refund_amount(make_orders(), "o1") == 1000.0


def test_refund_full_explicit():
    assert calculate_refund_amount(make_orders(), "o1", "full") == 1000.0


def test_refund_partial():
    assert calculate_refund_amount(make_orders(), "o1", "partial") == 800.0


def test_refund_no_shipping():
    assert calculate_refund_amount(make_orders(), "o1", "no_shipping") == 900.0


def test_refund_unknown_policy_defaults_to_full():
    assert calculate_refund_amount(make_orders(), "o1", "weird") == 1000.0


def test_refund_policy_case_sensitive_falls_back_to_full():
    assert calculate_refund_amount(make_orders(), "o1", "PARTIAL") == 1000.0


def test_refund_rounded():
    assert calculate_refund_amount(make_orders(), "o2", "partial") == round(59.99 * 0.8, 2)


def test_refund_zero_total():
    assert calculate_refund_amount(make_orders(), "o3", "partial") == 0.0


def test_refund_missing_order_returns_none():
    assert calculate_refund_amount(make_orders(), "o999") is None


def test_refund_empty_orders_returns_none():
    assert calculate_refund_amount({}, "o1") is None


def test_refund_order_missing_total_raises():
    with pytest.raises(KeyError):
        calculate_refund_amount({"o1": {}}, "o1")


def test_refund_non_numeric_total_raises():
    with pytest.raises(TypeError):
        calculate_refund_amount({"o1": {"total": "100"}}, "o1", "partial")


def test_refund_none_orders_raises():
    with pytest.raises(TypeError):
        calculate_refund_amount(None, "o1")
