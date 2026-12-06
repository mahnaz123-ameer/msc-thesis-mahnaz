import pytest
from transactions import reverse_transaction


def txn(t, amount):
    return {"type": t, "amount": amount, "description": ""}


def test_reverse_withdrawal_adds_credit():
    h = {"A1": [txn("withdrawal", 100)]}
    assert reverse_transaction(h, "A1", 0) == (True, "Transaction reversed")
    assert h["A1"][-1] == {"type": "credit", "amount": 100, "description": "Reversal of transaction 0"}


def test_reverse_debit_adds_credit():
    h = {"A1": [txn("debit", 30)]}
    reverse_transaction(h, "A1", 0)
    assert h["A1"][-1]["type"] == "credit"


def test_reverse_deposit_adds_debit():
    h = {"A1": [txn("deposit", 500)]}
    reverse_transaction(h, "A1", 0)
    assert h["A1"][-1]["type"] == "debit"
    assert h["A1"][-1]["amount"] == 500


def test_reverse_transfer_out_adds_debit():
    h = {"A1": [txn("transfer_out", 20)]}
    reverse_transaction(h, "A1", 0)
    assert h["A1"][-1]["type"] == "debit"


def test_original_unchanged():
    h = {"A1": [txn("withdrawal", 100)]}
    reverse_transaction(h, "A1", 0)
    assert h["A1"][0] == txn("withdrawal", 100)
    assert len(h["A1"]) == 2


def test_reverse_last_index():
    h = {"A1": [txn("deposit", 1), txn("withdrawal", 2)]}
    ok, _ = reverse_transaction(h, "A1", 1)
    assert ok is True
    assert h["A1"][-1]["description"] == "Reversal of transaction 1"
    assert h["A1"][-1]["amount"] == 2


def test_index_out_of_range():
    h = {"A1": [txn("deposit", 1)]}
    assert reverse_transaction(h, "A1", 1) == (False, "Transaction not found")
    assert len(h["A1"]) == 1


def test_negative_index_rejected():
    h = {"A1": [txn("deposit", 1)]}
    assert reverse_transaction(h, "A1", -1) == (False, "Transaction not found")


def test_unknown_account():
    assert reverse_transaction({}, "A1", 0) == (False, "Transaction not found")


def test_empty_account_history():
    assert reverse_transaction({"A1": []}, "A1", 0) == (False, "Transaction not found")


def test_reversal_can_itself_be_reversed():
    h = {"A1": [txn("withdrawal", 100)]}
    reverse_transaction(h, "A1", 0)
    reverse_transaction(h, "A1", 1)
    assert h["A1"][-1]["type"] == "credit" or h["A1"][-1]["type"] == "debit"
    assert h["A1"][2]["type"] == "debit"


def test_none_index_raises():
    with pytest.raises(TypeError):
        reverse_transaction({"A1": [txn("deposit", 1)]}, "A1", None)


def test_string_index_raises():
    with pytest.raises(TypeError):
        reverse_transaction({"A1": [txn("deposit", 1)]}, "A1", "0")
