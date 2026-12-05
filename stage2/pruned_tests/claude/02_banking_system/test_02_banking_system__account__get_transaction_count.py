import pytest

from account import get_transaction_count


@pytest.fixture
def accounts():
    return {
        "ACC001": {"transactions": [100, -50, 200]},
        "ACC002": {"transactions": []},
        "ACC003": {"transactions": [{"amount": 10}]},
    }


def test_counts_multiple_transactions(accounts):
    assert get_transaction_count(accounts, "ACC001") == 3


def test_single_transaction(accounts):
    assert get_transaction_count(accounts, "ACC003") == 1


def test_no_transactions_returns_zero(accounts):
    assert get_transaction_count(accounts, "ACC002") == 0


def test_missing_account_returns_zero(accounts):
    assert get_transaction_count(accounts, "UNKNOWN") == 0


def test_empty_accounts_returns_zero():
    assert get_transaction_count({}, "ACC001") == 0


def test_large_number_of_transactions():
    accounts = {"A": {"transactions": list(range(10000))}}
    assert get_transaction_count(accounts, "A") == 10000


def test_transactions_as_tuple():
    accounts = {"A": {"transactions": (1, 2)}}
    assert get_transaction_count(accounts, "A") == 2


def test_returns_int(accounts):
    assert isinstance(get_transaction_count(accounts, "ACC001"), int)


def test_does_not_modify_accounts(accounts):
    before = {k: list(v["transactions"]) for k, v in accounts.items()}
    get_transaction_count(accounts, "ACC001")
    assert {k: v["transactions"] for k, v in accounts.items()} == before


def test_none_account_id_returns_zero(accounts):
    assert get_transaction_count(accounts, None) == 0


def test_missing_transactions_key_raises_key_error():
    with pytest.raises(KeyError):
        get_transaction_count({"A": {"balance": 1}}, "A")


def test_transactions_none_raises_type_error():
    with pytest.raises(TypeError):
        get_transaction_count({"A": {"transactions": None}}, "A")


def test_accounts_none_raises_type_error():
    with pytest.raises(TypeError):
        get_transaction_count(None, "A")


def test_unhashable_account_id_raises_type_error(accounts):
    with pytest.raises(TypeError):
        get_transaction_count(accounts, {"id": 1})
