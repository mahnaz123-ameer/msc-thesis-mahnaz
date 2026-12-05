import pytest
from driver import withdraw_earnings


def test_withdraw_earnings_normal():
    drivers = {"D1": {"balance": 500}}
    ok, msg = withdraw_earnings(drivers, "D1", 200)
    assert ok is True
    assert msg == "Withdrawal of 200 successful"
    assert drivers["D1"]["balance"] == 300


def test_withdraw_earnings_exact_balance():
    drivers = {"D1": {"balance": 125.5}}
    ok, msg = withdraw_earnings(drivers, "D1", 125.5)
    assert ok is True
    assert msg == "Withdrawal of 125.5 successful"
    assert drivers["D1"]["balance"] == 0.0


def test_withdraw_earnings_driver_not_found():
    ok, msg = withdraw_earnings({}, "D1", 50)
    assert ok is False
    assert msg == "Driver not found"


@pytest.mark.parametrize("amount", [0, -10, -0.01])
def test_withdraw_earnings_invalid_amount(amount):
    drivers = {"D1": {"balance": 100}}
    ok, msg = withdraw_earnings(drivers, "D1", amount)
    assert ok is False
    assert msg == "Invalid amount"
    assert drivers["D1"]["balance"] == 100


def test_withdraw_earnings_insufficient_balance():
    drivers = {"D1": {"balance": 100}}
    ok, msg = withdraw_earnings(drivers, "D1", 100.01)
    assert ok is False
    assert msg == "Insufficient balance"
    assert drivers["D1"]["balance"] == 100


def test_withdraw_earnings_invalid_type_raises():
    drivers = {"D1": {"balance": 100}}
    with pytest.raises(TypeError):
        withdraw_earnings(drivers, "D1", None)
