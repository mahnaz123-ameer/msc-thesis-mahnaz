import pytest
from transactions import calculate_monthly_spending


def txn(t, amount):
    return {"type": t, "amount": amount, "description": ""}


def test_sums_all_debit_types():
    h = {"A1": [txn("withdrawal", 100), txn("transfer_out", 200), txn("debit", 50)]}
    assert calculate_monthly_spending(h, "A1") == 350


def test_ignores_credit_types():
    h = {"A1": [txn("deposit", 1000), txn("transfer_in", 500), txn("credit", 20), txn("withdrawal", 30)]}
    assert calculate_monthly_spending(h, "A1") == 30


def test_only_credits_returns_zero():
    h = {"A1": [txn("deposit", 1000)]}
    assert calculate_monthly_spending(h, "A1") == 0


def test_unknown_types_ignored():
    h = {"A1": [txn("fee", 10), txn("Withdrawal", 10), txn("debit", 5)]}
    assert calculate_monthly_spending(h, "A1") == 5


def test_float_amounts():
    h = {"A1": [txn("debit", 0.1), txn("debit", 0.2)]}
    assert calculate_monthly_spending(h, "A1") == pytest.approx(0.3)


def test_unknown_account_returns_zero():
    assert calculate_monthly_spending({"A1": [txn("debit", 10)]}, "X") == 0


def test_empty_list_returns_zero():
    assert calculate_monthly_spending({"A1": []}, "A1") == 0


def test_empty_history():
    assert calculate_monthly_spending({}, "A1") == 0


def test_other_accounts_not_counted():
    h = {"A1": [txn("debit", 10)], "A2": [txn("debit", 99)]}
    assert calculate_monthly_spending(h, "A1") == 10


def test_missing_type_key_raises():
    with pytest.raises(KeyError):
        calculate_monthly_spending({"A1": [{"amount": 10}]}, "A1")


def test_missing_amount_key_raises():
    with pytest.raises(KeyError):
        calculate_monthly_spending({"A1": [{"type": "debit"}]}, "A1")


def test_none_history_raises():
    with pytest.raises(AttributeError):
        calculate_monthly_spending(None, "A1")
