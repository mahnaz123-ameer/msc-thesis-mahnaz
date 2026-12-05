import pytest
from driver import withdraw_earnings


def test_successful_withdrawal():
    drivers = {"D1": {"balance": 100}}
    assert withdraw_earnings(drivers, "D1", 40) == (True, "Withdrawal of 40 successful")
    assert drivers["D1"]["balance"] == 60


def test_withdraw_full_balance():
    drivers = {"D1": {"balance": 50}}
    ok, _ = withdraw_earnings(drivers, "D1", 50)
    assert ok is True
    assert drivers["D1"]["balance"] == 0


def test_insufficient_balance():
    drivers = {"D1": {"balance": 10}}
    assert withdraw_earnings(drivers, "D1", 10.01) == (False, "Insufficient balance")
    assert drivers["D1"]["balance"] == 10


def test_driver_not_found():
    assert withdraw_earnings({}, "D1", 10) == (False, "Driver not found")


def test_zero_amount_invalid():
    drivers = {"D1": {"balance": 10}}
    assert withdraw_earnings(drivers, "D1", 0) == (False, "Invalid amount")


def test_negative_amount_invalid():
    drivers = {"D1": {"balance": 10}}
    assert withdraw_earnings(drivers, "D1", -5) == (False, "Invalid amount")
    assert drivers["D1"]["balance"] == 10


def test_not_found_checked_first():
    assert withdraw_earnings({}, "D1", -5) == (False, "Driver not found")


def test_float_amount():
    drivers = {"D1": {"balance": 10.0}}
    ok, msg = withdraw_earnings(drivers, "D1", 2.5)
    assert ok is True
    assert msg == "Withdrawal of 2.5 successful"
    assert drivers["D1"]["balance"] == pytest.approx(7.5)


def test_multiple_withdrawals():
    drivers = {"D1": {"balance": 30}}
    withdraw_earnings(drivers, "D1", 10)
    withdraw_earnings(drivers, "D1", 10)
    assert withdraw_earnings(drivers, "D1", 20) == (False, "Insufficient balance")
    assert drivers["D1"]["balance"] == 10


def test_none_amount_raises():
    with pytest.raises(TypeError):
        withdraw_earnings({"D1": {"balance": 10}}, "D1", None)


def test_missing_balance_raises():
    with pytest.raises(KeyError):
        withdraw_earnings({"D1": {}}, "D1", 5)
