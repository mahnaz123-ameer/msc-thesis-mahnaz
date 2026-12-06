import pytest
from rider import deduct_wallet


def test_deduct_wallet_normal_and_exact():
    riders = {"U1": {"wallet_balance": 100}}
    ok, msg = deduct_wallet(riders, "U1", 40)
    assert ok is True
    assert msg == "Payment deducted"
    assert riders["U1"]["wallet_balance"] == 60

    ok2, _ = deduct_wallet(riders, "U1", 60)
    assert ok2 is True
    assert riders["U1"]["wallet_balance"] == 0


def test_deduct_wallet_rider_not_found():
    assert deduct_wallet({}, "U1", 10) == (False, "Rider not found")


@pytest.mark.parametrize("amt", [0, -10])
def test_deduct_wallet_invalid_amount(amt):
    riders = {"U1": {"wallet_balance": 100}}
    assert deduct_wallet(riders, "U1", amt) == (False, "Invalid amount")


def test_deduct_wallet_insufficient_balance():
    riders = {"U1": {"wallet_balance": 50}}
    ok, msg = deduct_wallet(riders, "U1", 50.01)
    assert ok is False
    assert msg == "Insufficient wallet balance"
    assert riders["U1"]["wallet_balance"] == 50
