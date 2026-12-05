import pytest
from mobile_banking import transfer_to_bank


def make_wallets(balance=10000):
    return {"W1": {"balance": balance}}


def test_successful_transfer():
    w = make_wallets()
    assert transfer_to_bank(w, "W1", "ACC1", 1000) == (True, "Transferred 1000 to bank. Fee: 15.0")
    assert w["W1"]["balance"] == pytest.approx(10000 - 1015)


def test_minimum_transfer():
    w = make_wallets()
    ok, msg = transfer_to_bank(w, "W1", "ACC1", 50)
    assert ok is True
    assert msg == "Transferred 50 to bank. Fee: 0.75"
    assert w["W1"]["balance"] == pytest.approx(10000 - 50.75)


def test_fee_rounded_to_two_decimals():
    w = make_wallets()
    _, msg = transfer_to_bank(w, "W1", "ACC1", 333)
    assert msg.endswith("Fee: 5.0") or msg.endswith("Fee: 4.99") or msg.endswith("Fee: 5.00")
    assert msg.endswith("Fee: " + str(round(333 * 0.015, 2)))


def test_exact_balance_for_total():
    w = make_wallets(1015)
    ok, _ = transfer_to_bank(w, "W1", "ACC1", 1000)
    assert ok is True
    assert w["W1"]["balance"] == pytest.approx(0)


def test_insufficient_due_to_fee():
    w = make_wallets(1000)
    assert transfer_to_bank(w, "W1", "ACC1", 1000) == (False, "Insufficient balance")
    assert w["W1"]["balance"] == 1000


def test_below_minimum():
    assert transfer_to_bank(make_wallets(), "W1", "ACC1", 49) == (False, "Minimum transfer is 50")


def test_zero_amount():
    assert transfer_to_bank(make_wallets(), "W1", "ACC1", 0) == (False, "Minimum transfer is 50")


def test_negative_amount():
    assert transfer_to_bank(make_wallets(), "W1", "ACC1", -100) == (False, "Minimum transfer is 50")


def test_wallet_not_found():
    assert transfer_to_bank(make_wallets(), "X", "ACC1", 100) == (False, "Wallet not found")


def test_empty_wallets():
    assert transfer_to_bank({}, "W1", "ACC1", 100) == (False, "Wallet not found")


def test_none_amount_raises():
    with pytest.raises(TypeError):
        transfer_to_bank(make_wallets(), "W1", "ACC1", None)


def test_string_amount_raises():
    with pytest.raises(TypeError):
        transfer_to_bank(make_wallets(), "W1", "ACC1", "100")
