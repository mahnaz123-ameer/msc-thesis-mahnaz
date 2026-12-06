import pytest

import mobile_banking
from mobile_banking import send_money


def test_send_money_success_updates_balances_and_message(monkeypatch):
    monkeypatch.setattr(mobile_banking, "calculate_send_money_fee", lambda amt: 15.0, raising=False)
    wallets = {
        "W1": {"balance": 1000.0},
        "W2": {"balance": 200.0},
    }

    ok, msg = send_money(wallets, "W1", "W2", 300.0)

    assert ok is True
    assert msg == "Sent 300.0. Fee: 15.0"
    assert wallets["W1"]["balance"] == 685.0
    assert wallets["W2"]["balance"] == 500.0


def test_send_money_at_exact_limit_with_zero_fee(monkeypatch):
    monkeypatch.setattr(mobile_banking, "calculate_send_money_fee", lambda amt: 0, raising=False)
    wallets = {
        "W1": {"balance": 25000},
        "W2": {"balance": 0},
    }

    ok, msg = send_money(wallets, "W1", "W2", 25000)

    assert ok is True
    assert msg == "Sent 25000. Fee: 0"
    assert wallets["W1"]["balance"] == 0
    assert wallets["W2"]["balance"] == 25000


def test_send_money_wallet_not_found():
    wallets = {"W1": {"balance": 500.0}}

    ok_missing_to, msg_missing_to = send_money(wallets, "W1", "W999", 100.0)
    ok_missing_from, msg_missing_from = send_money(wallets, "W999", "W1", 100.0)

    assert ok_missing_to is False
    assert msg_missing_to == "Wallet not found"
    assert ok_missing_from is False
    assert msg_missing_from == "Wallet not found"
    assert wallets["W1"]["balance"] == 500.0


def test_send_money_insufficient_balance_for_amount():
    wallets = {
        "W1": {"balance": 99.0},
        "W2": {"balance": 50.0},
    }

    ok, msg = send_money(wallets, "W1", "W2", 100.0)

    assert ok is False
    assert msg == "Insufficient balance"
    assert wallets["W1"]["balance"] == 99.0
    assert wallets["W2"]["balance"] == 50.0


def test_send_money_zero_and_negative_amount_edge_case():
    wallets = {
        "W1": {"balance": 500.0},
        "W2": {"balance": 100.0},
    }

    ok_zero, msg_zero = send_money(wallets, "W1", "W2", 0)
    ok_neg, msg_neg = send_money(wallets, "W1", "W2", -10)

    assert ok_zero is False
    assert msg_zero == "Amount must be positive"
    assert ok_neg is False
    assert msg_neg == "Amount must be positive"
    assert wallets["W1"]["balance"] == 500.0
    assert wallets["W2"]["balance"] == 100.0


def test_send_money_exceeds_transaction_limit():
    wallets = {
        "W1": {"balance": 50000.0},
        "W2": {"balance": 0.0},
    }

    ok, msg = send_money(wallets, "W1", "W2", 25000.01)

    assert ok is False
    assert msg == "Exceeds single transaction limit of 25,000"
    assert wallets["W1"]["balance"] == 50000.0
    assert wallets["W2"]["balance"] == 0.0


def test_send_money_insufficient_balance_including_fee(monkeypatch):
    monkeypatch.setattr(mobile_banking, "calculate_send_money_fee", lambda amt: 20.0, raising=False)
    wallets = {
        "W1": {"balance": 210.0},
        "W2": {"balance": 100.0},
    }

    ok, msg = send_money(wallets, "W1", "W2", 200.0)

    assert ok is False
    assert msg == "Insufficient balance including fee"
    assert wallets["W1"]["balance"] == 210.0
    assert wallets["W2"]["balance"] == 100.0


def test_send_money_invalid_types_raise_expected_exceptions():
    wallets = {
        "W1": {"balance": 500.0},
        "W2": {"balance": 100.0},
    }

    with pytest.raises(TypeError):
        send_money(wallets, "W1", "W2", "100")  # type: ignore[arg-type]

    with pytest.raises(TypeError):
        send_money(wallets, ["unhashable"], "W2", 50.0)  # type: ignore[arg-type]
