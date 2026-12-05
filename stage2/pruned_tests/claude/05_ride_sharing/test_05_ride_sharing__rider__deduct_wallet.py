import pytest
from rider import deduct_wallet


def make_riders(balance=100):
    return {"u1": {"wallet_balance": balance}}


def test_deduct_success():
    riders = make_riders()
    assert deduct_wallet(riders, "u1", 30) == (True, "Payment deducted")
    assert riders["u1"]["wallet_balance"] == 70


def test_deduct_entire_balance():
    riders = make_riders()
    assert deduct_wallet(riders, "u1", 100) == (True, "Payment deducted")
    assert riders["u1"]["wallet_balance"] == 0


def test_deduct_float_amount():
    riders = make_riders(10.5)
    deduct_wallet(riders, "u1", 0.5)
    assert riders["u1"]["wallet_balance"] == 10.0


def test_insufficient_balance():
    riders = make_riders(50)
    assert deduct_wallet(riders, "u1", 50.01) == (False, "Insufficient wallet balance")
    assert riders["u1"]["wallet_balance"] == 50


def test_zero_balance_insufficient():
    assert deduct_wallet(make_riders(0), "u1", 1) == (False, "Insufficient wallet balance")


def test_rider_not_found():
    assert deduct_wallet(make_riders(), "u2", 10) == (False, "Rider not found")


def test_zero_amount_invalid():
    riders = make_riders()
    assert deduct_wallet(riders, "u1", 0) == (False, "Invalid amount")
    assert riders["u1"]["wallet_balance"] == 100


def test_negative_amount_invalid():
    riders = make_riders()
    assert deduct_wallet(riders, "u1", -10) == (False, "Invalid amount")
    assert riders["u1"]["wallet_balance"] == 100


def test_check_order_not_found_first():
    assert deduct_wallet({}, "u1", -10) == (False, "Rider not found")


def test_check_order_invalid_before_insufficient():
    assert deduct_wallet(make_riders(0), "u1", 0) == (False, "Invalid amount")


def test_successive_deductions():
    riders = make_riders()
    deduct_wallet(riders, "u1", 60)
    assert deduct_wallet(riders, "u1", 60) == (False, "Insufficient wallet balance")
    assert riders["u1"]["wallet_balance"] == 40


def test_string_amount_raises():
    with pytest.raises(TypeError):
        deduct_wallet(make_riders(), "u1", "10")


def test_missing_wallet_key_raises():
    with pytest.raises(KeyError):
        deduct_wallet({"u1": {}}, "u1", 10)
