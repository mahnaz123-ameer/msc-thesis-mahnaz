import pytest
from mobile_banking import mobile_recharge


def make_wallets(balance=500):
    return {"W1": {"balance": balance}}


def test_successful_recharge():
    w = make_wallets()
    assert mobile_recharge(w, "W1", "01712345678", 100) == (True, "Recharged 100 to 01712345678")
    assert w["W1"]["balance"] == 400


def test_minimum_amount_ok():
    w = make_wallets()
    ok, _ = mobile_recharge(w, "W1", "01712345678", 10)
    assert ok is True
    assert w["W1"]["balance"] == 490


def test_maximum_amount_ok():
    w = make_wallets(2000)
    ok, _ = mobile_recharge(w, "W1", "01712345678", 1000)
    assert ok is True
    assert w["W1"]["balance"] == 1000


def test_exact_balance_ok():
    w = make_wallets(100)
    ok, _ = mobile_recharge(w, "W1", "01712345678", 100)
    assert ok is True
    assert w["W1"]["balance"] == 0


def test_integer_phone_number_with_11_digits():
    w = make_wallets()
    ok, msg = mobile_recharge(w, "W1", 17123456789, 50)
    assert ok is True
    assert msg == "Recharged 50 to 17123456789"


def test_wallet_not_found():
    assert mobile_recharge(make_wallets(), "X", "01712345678", 100) == (False, "Wallet not found")


def test_below_minimum():
    assert mobile_recharge(make_wallets(), "W1", "01712345678", 9) == (False, "Minimum recharge amount is 10")


def test_above_maximum():
    assert mobile_recharge(make_wallets(5000), "W1", "01712345678", 1001) == (False, "Maximum recharge amount is 1000")


def test_negative_amount():
    assert mobile_recharge(make_wallets(), "W1", "01712345678", -5) == (False, "Minimum recharge amount is 10")


def test_insufficient_balance():
    w = make_wallets(50)
    assert mobile_recharge(w, "W1", "01712345678", 100) == (False, "Insufficient balance")
    assert w["W1"]["balance"] == 50


def test_short_phone_number():
    w = make_wallets()
    assert mobile_recharge(w, "W1", "0171234567", 100) == (False, "Invalid phone number")
    assert w["W1"]["balance"] == 500


def test_long_phone_number():
    assert mobile_recharge(make_wallets(), "W1", "017123456789", 100) == (False, "Invalid phone number")


def test_empty_phone_number():
    assert mobile_recharge(make_wallets(), "W1", "", 100) == (False, "Invalid phone number")


def test_balance_checked_before_phone():
    assert mobile_recharge(make_wallets(5), "W1", "123", 100) == (False, "Insufficient balance")


def test_none_amount_raises():
    with pytest.raises(TypeError):
        mobile_recharge(make_wallets(), "W1", "01712345678", None)
