import re
import pytest
from mobile_banking import cash_out


def make_wallets(balance=10000):
    return {"W1": {"balance": balance}}


def _fee_from(msg):
    m = re.search(r"Fee: (.+)$", msg)
    assert m is not None
    return float(m.group(1))


def test_successful_cash_out_deducts_amount_and_fee():
    w = make_wallets()
    ok, msg = cash_out(w, "W1", 1000)
    assert ok is True
    assert msg.startswith("Cash out of 1000 successful. Fee: ")
    fee = _fee_from(msg)
    assert fee >= 0
    assert w["W1"]["balance"] == pytest.approx(10000 - 1000 - fee)


def test_fee_is_positive_for_normal_amount():
    w = make_wallets()
    _, msg = cash_out(w, "W1", 1000)
    assert _fee_from(msg) > 0


def test_insufficient_balance_for_amount():
    w = make_wallets(500)
    assert cash_out(w, "W1", 1000) == (False, "Insufficient balance")
    assert w["W1"]["balance"] == 500


def test_insufficient_balance_due_to_fee():
    w = make_wallets(1000)
    ok, msg = cash_out(w, "W1", 1000)
    assert (ok, msg) == (False, "Insufficient balance")
    assert w["W1"]["balance"] == 1000


def test_wallet_not_found():
    assert cash_out(make_wallets(), "X", 100) == (False, "Wallet not found")


def test_zero_amount():
    assert cash_out(make_wallets(), "W1", 0) == (False, "Invalid amount")


def test_negative_amount():
    w = make_wallets()
    assert cash_out(w, "W1", -100) == (False, "Invalid amount")
    assert w["W1"]["balance"] == 10000


def test_zero_balance():
    assert cash_out(make_wallets(0), "W1", 10) == (False, "Insufficient balance")


def test_multiple_cash_outs_reduce_balance():
    w = make_wallets()
    cash_out(w, "W1", 100)
    b1 = w["W1"]["balance"]
    cash_out(w, "W1", 100)
    assert w["W1"]["balance"] < b1


def test_none_amount_raises():
    with pytest.raises(TypeError):
        cash_out(make_wallets(), "W1", None)


def test_string_amount_raises():
    with pytest.raises(TypeError):
        cash_out(make_wallets(), "W1", "100")
