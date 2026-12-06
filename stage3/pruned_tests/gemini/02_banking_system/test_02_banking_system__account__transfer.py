import pytest

from account import transfer


def _make_account(balance=1000.0, active=True, frozen=False, transactions=None):
    return {
        "balance": balance,
        "active": active,
        "frozen": frozen,
        "transactions": list(transactions) if transactions is not None else [],
    }


def test_transfer_success_updates_balances_and_transactions():
    accounts = {
        "A1": _make_account(balance=500.0, transactions=[("deposit", 500.0)]),
        "A2": _make_account(balance=200.0),
    }

    ok, msg = transfer(accounts, "A1", "A2", 150.0)

    assert ok is True
    assert msg == "Transfer successful"
    assert accounts["A1"]["balance"] == 350.0
    assert accounts["A2"]["balance"] == 350.0
    assert accounts["A1"]["transactions"] == [("deposit", 500.0), ("transfer_out", 150.0)]
    assert accounts["A2"]["transactions"] == [("transfer_in", 150.0)]


def test_transfer_entire_balance_edge_case():
    accounts = {
        "A1": _make_account(balance=250.0),
        "A2": _make_account(balance=50.0),
    }

    ok, msg = transfer(accounts, "A1", "A2", 250.0)

    assert ok is True
    assert msg == "Transfer successful"
    assert accounts["A1"]["balance"] == 0.0
    assert accounts["A2"]["balance"] == 300.0


def test_transfer_to_same_account():
    accounts = {
        "A1": _make_account(balance=400.0),
    }

    ok, msg = transfer(accounts, "A1", "A1", 100.0)

    assert ok is True
    assert msg == "Transfer successful"
    assert accounts["A1"]["balance"] == 400.0
    assert accounts["A1"]["transactions"] == [("transfer_out", 100.0), ("transfer_in", 100.0)]


def test_transfer_missing_account_returns_not_found():
    accounts = {"A1": _make_account(balance=500.0)}

    ok_missing_to, msg_missing_to = transfer(accounts, "A1", "MISSING", 50.0)
    ok_missing_from, msg_missing_from = transfer(accounts, "MISSING", "A1", 50.0)

    assert ok_missing_to is False
    assert msg_missing_to == "Account not found"
    assert ok_missing_from is False
    assert msg_missing_from == "Account not found"
    assert accounts["A1"]["balance"] == 500.0


def test_transfer_inactive_account_rejected():
    accounts = {
        "ACTIVE": _make_account(balance=500.0, active=True),
        "CLOSED": _make_account(balance=500.0, active=False),
    }

    ok_to_closed, msg_to_closed = transfer(accounts, "ACTIVE", "CLOSED", 50.0)
    ok_from_closed, msg_from_closed = transfer(accounts, "CLOSED", "ACTIVE", 50.0)

    assert ok_to_closed is False
    assert msg_to_closed == "One or both accounts are closed"
    assert ok_from_closed is False
    assert msg_from_closed == "One or both accounts are closed"
    assert accounts["ACTIVE"]["balance"] == 500.0


def test_transfer_frozen_sender_rejected_but_frozen_recipient_allowed():
    accounts = {
        "FROZEN_SENDER": _make_account(balance=500.0, frozen=True),
        "FROZEN_RECIPIENT": _make_account(balance=200.0, frozen=True),
        "NORMAL": _make_account(balance=300.0, frozen=False),
    }

    ok_blocked, msg_blocked = transfer(accounts, "FROZEN_SENDER", "NORMAL", 50.0)
    ok_allowed, msg_allowed = transfer(accounts, "NORMAL", "FROZEN_RECIPIENT", 50.0)

    assert ok_blocked is False
    assert msg_blocked == "Sender account is frozen"
    assert accounts["FROZEN_SENDER"]["balance"] == 500.0

    assert ok_allowed is True
    assert msg_allowed == "Transfer successful"
    assert accounts["NORMAL"]["balance"] == 250.0
    assert accounts["FROZEN_RECIPIENT"]["balance"] == 250.0


def test_transfer_zero_or_negative_amount_rejected():
    accounts = {
        "A1": _make_account(balance=500.0),
        "A2": _make_account(balance=200.0),
    }

    ok_zero, msg_zero = transfer(accounts, "A1", "A2", 0)
    ok_neg, msg_neg = transfer(accounts, "A1", "A2", -25.0)

    assert ok_zero is False
    assert msg_zero == "Transfer amount must be positive"
    assert ok_neg is False
    assert msg_neg == "Transfer amount must be positive"
    assert accounts["A1"]["balance"] == 500.0
    assert accounts["A2"]["balance"] == 200.0


def test_transfer_insufficient_balance_rejected():
    accounts = {
        "A1": _make_account(balance=99.99),
        "A2": _make_account(balance=200.0),
    }

    ok, msg = transfer(accounts, "A1", "A2", 100.0)

    assert ok is False
    assert msg == "Insufficient balance"
    assert accounts["A1"]["balance"] == 99.99
    assert accounts["A2"]["balance"] == 200.0
    assert accounts["A1"]["transactions"] == []
    assert accounts["A2"]["transactions"] == []


def test_transfer_invalid_types_raise_expected_exceptions():
    accounts = {
        "A1": _make_account(balance=500.0),
        "A2": _make_account(balance=200.0),
    }

    with pytest.raises(TypeError):
        transfer(accounts, "A1", "A2", "50")  # type: ignore[arg-type]

    with pytest.raises(TypeError):
        transfer(accounts, ["unhashable"], "A2", 50.0)  # type: ignore[arg-type]
