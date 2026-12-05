import pytest
from mobile_banking import cash_in


def make_wallets():
    return {"W1": {"balance": 1000}}


def test_successful_cash_in():
    w = make_wallets()
    assert cash_in(w, "W1", 500) == (True, "Cash in of 500 successful")
    assert w["W1"]["balance"] == 1500


def test_cash_in_at_limit():
    w = make_wallets()
    ok, msg = cash_in(w, "W1", 30000)
    assert ok is True
    assert w["W1"]["balance"] == 31000


def test_cash_in_over_limit():
    w = make_wallets()
    assert cash_in(w, "W1", 30001) == (False, "Single cash-in limit is 30,000")
    assert w["W1"]["balance"] == 1000


def test_cash_in_float_amount():
    w = make_wallets()
    ok, msg = cash_in(w, "W1", 0.5)
    assert ok is True
    assert msg == "Cash in of 0.5 successful"
    assert w["W1"]["balance"] == pytest.approx(1000.5)


def test_multiple_cash_ins():
    w = make_wallets()
    cash_in(w, "W1", 100)
    cash_in(w, "W1", 200)
    assert w["W1"]["balance"] == 1300


def test_wallet_not_found():
    w = make_wallets()
    assert cash_in(w, "W2", 100) == (False, "Wallet not found")


def test_zero_amount():
    w = make_wallets()
    assert cash_in(w, "W1", 0) == (False, "Invalid amount")
    assert w["W1"]["balance"] == 1000


def test_negative_amount():
    w = make_wallets()
    assert cash_in(w, "W1", -10) == (False, "Invalid amount")


def test_empty_wallets():
    assert cash_in({}, "W1", 100) == (False, "Wallet not found")


def test_none_amount_raises():
    with pytest.raises(TypeError):
        cash_in(make_wallets(), "W1", None)


def test_string_amount_raises():
    with pytest.raises(TypeError):
        cash_in(make_wallets(), "W1", "100")
