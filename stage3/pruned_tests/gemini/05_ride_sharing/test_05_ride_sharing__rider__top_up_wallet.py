import pytest
from rider import top_up_wallet


def test_top_up_wallet_normal():
    riders = {"U1": {"wallet_balance": 20}}
    ok, msg = top_up_wallet(riders, "U1", 80)
    assert ok is True
    assert msg == "Wallet topped up by 80"
    assert riders["U1"]["wallet_balance"] == 100


def test_top_up_wallet_rider_not_found():
    assert top_up_wallet({}, "U1", 50) == (False, "Rider not found")


@pytest.mark.parametrize("amt", [0, -10, -0.5])
def test_top_up_wallet_invalid_amount(amt):
    riders = {"U1": {"wallet_balance": 20}}
    ok, msg = top_up_wallet(riders, "U1", amt)
    assert ok is False
    assert msg == "Invalid amount"
    assert riders["U1"]["wallet_balance"] == 20
