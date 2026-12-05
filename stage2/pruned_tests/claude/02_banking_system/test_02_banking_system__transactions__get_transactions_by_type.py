import pytest
from transactions import get_transactions_by_type


def txn(t, amount):
    return {"type": t, "amount": amount, "description": ""}


@pytest.fixture
def history():
    return {
        "A1": [txn("deposit", 100), txn("withdrawal", 50), txn("deposit", 200), txn("transfer_out", 10)],
        "A2": [txn("deposit", 999)],
    }


def test_filter_deposits(history):
    result = get_transactions_by_type(history, "A1", "deposit")
    assert [t["amount"] for t in result] == [100, 200]


def test_filter_single_match(history):
    assert get_transactions_by_type(history, "A1", "withdrawal") == [txn("withdrawal", 50)]


def test_no_match_returns_empty(history):
    assert get_transactions_by_type(history, "A1", "credit") == []


def test_case_sensitive(history):
    assert get_transactions_by_type(history, "A1", "Deposit") == []


def test_unknown_account(history):
    assert get_transactions_by_type(history, "X", "deposit") == []


def test_empty_history():
    assert get_transactions_by_type({}, "A1", "deposit") == []


def test_other_account_not_included(history):
    result = get_transactions_by_type(history, "A2", "deposit")
    assert result == [txn("deposit", 999)]


def test_returns_new_list_with_same_objects(history):
    result = get_transactions_by_type(history, "A1", "deposit")
    assert result is not history["A1"]
    assert result[0] is history["A1"][0]


def test_order_preserved(history):
    result = get_transactions_by_type(history, "A1", "deposit")
    assert result == [history["A1"][0], history["A1"][2]]


def test_none_type_matches_nothing(history):
    assert get_transactions_by_type(history, "A1", None) == []


def test_missing_type_key_raises():
    with pytest.raises(KeyError):
        get_transactions_by_type({"A1": [{"amount": 1}]}, "A1", "deposit")


def test_none_history_raises():
    with pytest.raises(AttributeError):
        get_transactions_by_type(None, "A1", "deposit")
