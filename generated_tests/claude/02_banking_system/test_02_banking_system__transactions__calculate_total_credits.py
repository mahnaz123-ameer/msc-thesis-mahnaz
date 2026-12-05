import pytest
from transactions import calculate_total_credits


def txn(t, amount):
    return {"type": t, "amount": amount, "description": ""}


def test_sums_all_credit_types():
    h = {"A1": [txn("deposit", 100), txn("transfer_in", 200), txn("credit", 50)]}
    assert calculate_total_credits(h, "A1") == 350


def test_ignores_debit_types():
    h = {"A1": [txn("withdrawal", 1000), txn("transfer_out", 500), txn("debit", 20), txn("deposit", 30)]}
    assert calculate_total_credits(h, "A1") == 30


def test_only_debits_returns_zero():
    assert calculate_total_credits({"A1": [txn("withdrawal", 10)]}, "A1") == 0


def test_type_match_is_case_sensitive():
    h = {"A1": [txn("Deposit", 10), txn("deposit", 5)]}
    assert calculate_total_credits(h, "A1") == 5


def test_float_amounts():
    h = {"A1": [txn("deposit", 0.1), txn("credit", 0.2)]}
    assert calculate_total_credits(h, "A1") == pytest.approx(0.3)


def test_unknown_account_returns_zero():
    assert calculate_total_credits({"A1": [txn("deposit", 10)]}, "X") == 0


def test_empty_list_returns_zero():
    assert calculate_total_credits({"A1": []}, "A1") == 0


def test_empty_history():
    assert calculate_total_credits({}, "A1") == 0


def test_other_accounts_not_counted():
    h = {"A1": [txn("deposit", 10)], "A2": [txn("deposit", 99)]}
    assert calculate_total_credits(h, "A1") == 10


def test_missing_type_key_raises():
    with pytest.raises(KeyError):
        calculate_total_credits({"A1": [{"amount": 10}]}, "A1")


def test_missing_amount_key_raises():
    with pytest.raises(KeyError):
        calculate_total_credits({"A1": [{"type": "deposit"}]}, "A1")


def test_none_history_raises():
    with pytest.raises(AttributeError):
        calculate_total_credits(None, "A1")
