import copy

import pytest

from account import transfer


# ---------- Helpers ----------

def make_account(balance=1000, active=True, frozen=False, transactions=None):
    return {
        "balance": balance,
        "active": active,
        "frozen": frozen,
        "transactions": list(transactions) if transactions else [],
    }


def make_accounts():
    return {
        "A1": make_account(balance=1000),
        "A2": make_account(balance=500),
        "A3": make_account(balance=200),
    }


# ---------- Normal cases ----------

def test_successful_transfer_returns_true_and_message():
    accounts = make_accounts()
    assert transfer(accounts, "A1", "A2", 300) == (True, "Transfer successful")


def test_successful_transfer_debits_sender():
    accounts = make_accounts()
    transfer(accounts, "A1", "A2", 300)
    assert accounts["A1"]["balance"] == 700


def test_successful_transfer_credits_receiver():
    accounts = make_accounts()
    transfer(accounts, "A1", "A2", 300)
    assert accounts["A2"]["balance"] == 800


def test_total_money_is_conserved():
    accounts = make_accounts()
    total_before = sum(a["balance"] for a in accounts.values())
    transfer(accounts, "A1", "A2", 250)
    total_after = sum(a["balance"] for a in accounts.values())
    assert total_before == total_after


def test_transactions_are_recorded_on_both_accounts():
    accounts = make_accounts()
    transfer(accounts, "A1", "A2", 300)
    assert accounts["A1"]["transactions"] == [("transfer_out", 300)]
    assert accounts["A2"]["transactions"] == [("transfer_in", 300)]


def test_transactions_are_appended_to_existing_history():
    accounts = make_accounts()
    accounts["A1"]["transactions"] = [("deposit", 1000)]
    accounts["A2"]["transactions"] = [("deposit", 500)]
    transfer(accounts, "A1", "A2", 100)
    assert accounts["A1"]["transactions"] == [("deposit", 1000), ("transfer_out", 100)]
    assert accounts["A2"]["transactions"] == [("deposit", 500), ("transfer_in", 100)]


def test_third_account_is_not_affected():
    accounts = make_accounts()
    before = copy.deepcopy(accounts["A3"])
    transfer(accounts, "A1", "A2", 300)
    assert accounts["A3"] == before


def test_float_amount_transfer():
    accounts = make_accounts()
    assert transfer(accounts, "A1", "A2", 100.25) == (True, "Transfer successful")
    assert accounts["A1"]["balance"] == pytest.approx(899.75)
    assert accounts["A2"]["balance"] == pytest.approx(600.25)


def test_multiple_sequential_transfers():
    accounts = make_accounts()
    transfer(accounts, "A1", "A2", 100)
    transfer(accounts, "A2", "A3", 50)
    transfer(accounts, "A3", "A1", 25)
    assert accounts["A1"]["balance"] == 925
    assert accounts["A2"]["balance"] == 550
    assert accounts["A3"]["balance"] == 225
    assert len(accounts["A2"]["transactions"]) == 2


def test_transfer_to_frozen_receiver_is_allowed():
    accounts = make_accounts()
    accounts["A2"]["frozen"] = True
    assert transfer(accounts, "A1", "A2", 100) == (True, "Transfer successful")
    assert accounts["A2"]["balance"] == 600


def test_integer_account_ids_work():
    accounts = {1: make_account(100), 2: make_account(0)}
    assert transfer(accounts, 1, 2, 40) == (True, "Transfer successful")
    assert accounts[1]["balance"] == 60
    assert accounts[2]["balance"] == 40


# ---------- Edge cases: amount boundaries ----------

def test_transfer_entire_balance_is_allowed():
    accounts = make_accounts()
    assert transfer(accounts, "A3", "A1", 200) == (True, "Transfer successful")
    assert accounts["A3"]["balance"] == 0
    assert accounts["A1"]["balance"] == 1200


def test_transfer_one_more_than_balance_is_rejected():
    accounts = make_accounts()
    assert transfer(accounts, "A3", "A1", 201) == (False, "Insufficient balance")


def test_transfer_slightly_more_than_balance_is_rejected():
    accounts = make_accounts()
    assert transfer(accounts, "A3", "A1", 200.01) == (False, "Insufficient balance")


def test_smallest_positive_amount_is_allowed():
    accounts = make_accounts()
    assert transfer(accounts, "A1", "A2", 0.01) == (True, "Transfer successful")


def test_zero_amount_is_rejected():
    accounts = make_accounts()
    assert transfer(accounts, "A1", "A2", 0) == (
        False,
        "Transfer amount must be positive",
    )


def test_negative_amount_is_rejected():
    accounts = make_accounts()
    assert transfer(accounts, "A1", "A2", -50) == (
        False,
        "Transfer amount must be positive",
    )


def test_negative_amount_does_not_move_money():
    accounts = make_accounts()
    before = copy.deepcopy(accounts)
    transfer(accounts, "A1", "A2", -50)
    assert accounts == before


def test_sender_with_zero_balance_is_rejected():
    accounts = make_accounts()
    accounts["A3"]["balance"] = 0
    assert transfer(accounts, "A3", "A1", 1) == (False, "Insufficient balance")


def test_insufficient_balance_leaves_state_unchanged():
    accounts = make_accounts()
    before = copy.deepcopy(accounts)
    transfer(accounts, "A3", "A1", 10_000)
    assert accounts == before


# ---------- Edge cases: account existence ----------

def test_unknown_sender_returns_not_found():
    accounts = make_accounts()
    assert transfer(accounts, "NOPE", "A2", 100) == (False, "Account not found")


def test_unknown_receiver_returns_not_found():
    accounts = make_accounts()
    assert transfer(accounts, "A1", "NOPE", 100) == (False, "Account not found")


def test_both_unknown_returns_not_found():
    accounts = make_accounts()
    assert transfer(accounts, "X", "Y", 100) == (False, "Account not found")


def test_empty_accounts_returns_not_found():
    assert transfer({}, "A1", "A2", 100) == (False, "Account not found")


def test_not_found_leaves_state_unchanged():
    accounts = make_accounts()
    before = copy.deepcopy(accounts)
    transfer(accounts, "A1", "NOPE", 100)
    assert accounts == before


def test_account_id_is_case_sensitive():
    accounts = make_accounts()
    assert transfer(accounts, "a1", "A2", 100) == (False, "Account not found")


# ---------- Edge cases: account status ----------

def test_closed_sender_is_rejected():
    accounts = make_accounts()
    accounts["A1"]["active"] = False
    assert transfer(accounts, "A1", "A2", 100) == (
        False,
        "One or both accounts are closed",
    )


def test_closed_receiver_is_rejected():
    accounts = make_accounts()
    accounts["A2"]["active"] = False
    assert transfer(accounts, "A1", "A2", 100) == (
        False,
        "One or both accounts are closed",
    )


def test_both_closed_is_rejected():
    accounts = make_accounts()
    accounts["A1"]["active"] = False
    accounts["A2"]["active"] = False
    assert transfer(accounts, "A1", "A2", 100) == (
        False,
        "One or both accounts are closed",
    )


def test_closed_account_leaves_state_unchanged():
    accounts = make_accounts()
    accounts["A2"]["active"] = False
    before = copy.deepcopy(accounts)
    transfer(accounts, "A1", "A2", 100)
    assert accounts == before


def test_frozen_sender_is_rejected():
    accounts = make_accounts()
    accounts["A1"]["frozen"] = True
    assert transfer(accounts, "A1", "A2", 100) == (False, "Sender account is frozen")


def test_frozen_sender_leaves_state_unchanged():
    accounts = make_accounts()
    accounts["A1"]["frozen"] = True
    before = copy.deepcopy(accounts)
    transfer(accounts, "A1", "A2", 100)
    assert accounts == before


# ---------- Check order ----------

def test_not_found_checked_before_closed():
    accounts = make_accounts()
    accounts["A1"]["active"] = False
    assert transfer(accounts, "A1", "NOPE", 100) == (False, "Account not found")


def test_closed_checked_before_frozen():
    accounts = make_accounts()
    accounts["A1"]["active"] = False
    accounts["A1"]["frozen"] = True
    assert transfer(accounts, "A1", "A2", 100) == (
        False,
        "One or both accounts are closed",
    )


def test_frozen_checked_before_amount():
    accounts = make_accounts()
    accounts["A1"]["frozen"] = True
    assert transfer(accounts, "A1", "A2", -5) == (False, "Sender account is frozen")


def test_amount_checked_before_balance():
    accounts = make_accounts()
    accounts["A1"]["balance"] = 0
    assert transfer(accounts, "A1", "A2", 0) == (
        False,
        "Transfer amount must be positive",
    )


# ---------- Edge case: same account ----------

def test_transfer_to_same_account_keeps_balance():
    accounts = make_accounts()
    result = transfer(accounts, "A1", "A1", 100)
    assert result == (True, "Transfer successful")
    assert accounts["A1"]["balance"] == 1000
    assert accounts["A1"]["transactions"] == [
        ("transfer_out", 100),
        ("transfer_in", 100),
    ]


# ---------- Return value shape ----------

def test_return_value_is_two_tuple_of_bool_and_str():
    result = transfer(make_accounts(), "A1", "A2", 10)
    assert isinstance(result, tuple)
    assert len(result) == 2
    assert isinstance(result[0], bool)
    assert isinstance(result[1], str)


# ---------- Invalid inputs ----------

def test_none_accounts_raises_type_error():
    with pytest.raises(TypeError):
        transfer(None, "A1", "A2", 100)


def test_unhashable_account_id_raises_type_error():
    with pytest.raises(TypeError):
        transfer(make_accounts(), ["A1"], "A2", 100)


def test_none_amount_raises_type_error():
    with pytest.raises(TypeError):
        transfer(make_accounts(), "A1", "A2", None)


def test_string_amount_raises_type_error():
    with pytest.raises(TypeError):
        transfer(make_accounts(), "A1", "A2", "100")


def test_invalid_amount_type_leaves_state_unchanged():
    accounts = make_accounts()
    before = copy.deepcopy(accounts)
    with pytest.raises(TypeError):
        transfer(accounts, "A1", "A2", "100")
    assert accounts == before


def test_account_missing_active_key_raises_key_error():
    accounts = make_accounts()
    del accounts["A1"]["active"]
    with pytest.raises(KeyError):
        transfer(accounts, "A1", "A2", 100)


def test_account_missing_frozen_key_raises_key_error():
    accounts = make_accounts()
    del accounts["A1"]["frozen"]
    with pytest.raises(KeyError):
        transfer(accounts, "A1", "A2", 100)


def test_account_missing_balance_key_raises_key_error():
    accounts = make_accounts()
    del accounts["A1"]["balance"]
    with pytest.raises(KeyError):
        transfer(accounts, "A1", "A2", 100)


# ---------- Parametrized amount table ----------

@pytest.mark.parametrize(
    "amount, expected",
    [
        (1, (True, "Transfer successful")),
        (500, (True, "Transfer successful")),
        (1000, (True, "Transfer successful")),
        (1000.01, (False, "Insufficient balance")),
        (5000, (False, "Insufficient balance")),
        (0, (False, "Transfer amount must be positive")),
        (-0.01, (False, "Transfer amount must be positive")),
        (-1000, (False, "Transfer amount must be positive")),
    ],
)
def test_amount_table(amount, expected):
    accounts = make_accounts()
    assert transfer(accounts, "A1", "A2", amount) == expected
