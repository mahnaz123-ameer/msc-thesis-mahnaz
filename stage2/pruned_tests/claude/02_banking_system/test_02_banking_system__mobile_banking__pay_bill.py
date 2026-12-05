import pytest
from mobile_banking import pay_bill


def make_wallets(balance=1000):
    return {"W1": {"balance": balance}}


def test_pay_bill_default_type():
    w = make_wallets()
    assert pay_bill(w, "W1", "DESCO", 300) == (True, "Electricity bill of 300 paid to DESCO")
    assert w["W1"]["balance"] == 700


def test_pay_bill_custom_type():
    w = make_wallets()
    ok, msg = pay_bill(w, "W1", "WASA", 200, bill_type="water")
    assert ok is True
    assert msg == "Water bill of 200 paid to WASA"


def test_bill_type_capitalized():
    w = make_wallets()
    _, msg = pay_bill(w, "W1", "TITAS", 100, "GAS")
    assert msg.startswith("Gas bill")


def test_exact_balance():
    w = make_wallets(500)
    ok, _ = pay_bill(w, "W1", "B", 500)
    assert ok is True
    assert w["W1"]["balance"] == 0


def test_float_amount():
    w = make_wallets()
    ok, _ = pay_bill(w, "W1", "B", 99.99)
    assert ok is True
    assert w["W1"]["balance"] == pytest.approx(900.01)


def test_wallet_not_found():
    assert pay_bill(make_wallets(), "X", "B", 100) == (False, "Wallet not found")


def test_zero_amount():
    assert pay_bill(make_wallets(), "W1", "B", 0) == (False, "Invalid bill amount")


def test_negative_amount():
    w = make_wallets()
    assert pay_bill(w, "W1", "B", -10) == (False, "Invalid bill amount")
    assert w["W1"]["balance"] == 1000


def test_insufficient_balance():
    w = make_wallets(100)
    assert pay_bill(w, "W1", "B", 101) == (False, "Insufficient balance")
    assert w["W1"]["balance"] == 100


def test_empty_bill_type():
    w = make_wallets()
    ok, msg = pay_bill(w, "W1", "B", 10, bill_type="")
    assert ok is True
    assert msg == " bill of 10 paid to B"


def test_none_bill_type_raises():
    with pytest.raises(AttributeError):
        pay_bill(make_wallets(), "W1", "B", 10, bill_type=None)


def test_none_amount_raises():
    with pytest.raises(TypeError):
        pay_bill(make_wallets(), "W1", "B", None)
