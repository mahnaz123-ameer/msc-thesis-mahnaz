import pytest
from rider import top_up_wallet


def make_riders(balance=0):
    return {"u1": {"wallet_balance": balance}}


def test_top_up_success():
    riders = make_riders(10)
    assert top_up_wallet(riders, "u1", 50) == (True, "Wallet topped up by 50")
    assert riders["u1"]["wallet_balance"] == 60


def test_top_up_float():
    riders = make_riders()
    assert top_up_wallet(riders, "u1", 12.5) == (True, "Wallet topped up by 12.5")
    assert riders["u1"]["wallet_balance"] == 12.5


def test_multiple_top_ups():
    riders = make_riders()
    top_up_wallet(riders, "u1", 10)
    top_up_wallet(riders, "u1", 20)
    assert riders["u1"]["wallet_balance"] == 30


def test_rider_not_found():
    assert top_up_wallet(make_riders(), "u2", 10) == (False, "Rider not found")


def test_zero_amount_invalid():
    riders = make_riders(5)
    assert top_up_wallet(riders, "u1", 0) == (False, "Invalid amount")
    assert riders["u1"]["wallet_balance"] == 5


def test_negative_amount_invalid():
    riders = make_riders(5)
    assert top_up_wallet(riders, "u1", -1) == (False, "Invalid amount")
    assert riders["u1"]["wallet_balance"] == 5


def test_not_found_checked_first():
    assert top_up_wallet({}, "u1", -1) == (False, "Rider not found")


def test_string_amount_raises():
    with pytest.raises(TypeError):
        top_up_wallet(make_riders(), "u1", "10")


def test_missing_wallet_key_raises():
    with pytest.raises(KeyError):
        top_up_wallet({"u1": {}}, "u1", 10)
