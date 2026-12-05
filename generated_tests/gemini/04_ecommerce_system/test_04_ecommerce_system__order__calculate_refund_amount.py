import pytest
from order import calculate_refund_amount


def test_order_not_found():
    orders = {"ord1": {"total": 100.0}}
    result = calculate_refund_amount(orders, "ord2")
    assert result is None


def test_default_full_refund():
    orders = {"ord1": {"total": 150.0}}
    result = calculate_refund_amount(orders, "ord1")
    assert result == 150.0


def test_explicit_full_refund():
    orders = {"ord1": {"total": 200.0}}
    result = calculate_refund_amount(orders, "ord1", refund_policy="full")
    assert result == 200.0


def test_partial_refund():
    orders = {"ord1": {"total": 100.0}}
    result = calculate_refund_amount(orders, "ord1", refund_policy="partial")
    assert result == 80.0


def test_no_shipping_refund():
    orders = {"ord1": {"total": 200.0}}
    result = calculate_refund_amount(orders, "ord1", refund_policy="no_shipping")
    assert result == 180.0


def test_unknown_refund_policy_defaults_to_full():
    orders = {"ord1": {"total": 75.50}}
    result = calculate_refund_amount(orders, "ord1", refund_policy="unknown_policy")
    assert result == 75.50


def test_rounding_precision():
    orders = {"ord1": {"total": 33.33}}
    # 33.33 * 0.8 = 26.664 -> rounds to 26.66
    result = calculate_refund_amount(orders, "ord1", refund_policy="partial")
    assert result == 26.66


def test_zero_total_order():
    orders = {"ord1": {"total": 0.0}}
    result = calculate_refund_amount(orders, "ord1", refund_policy="partial")
    assert result == 0.0
