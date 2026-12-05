import pytest
from account import create_account


def test_create_default_savings_account():
    accounts = {}
    assert create_account(accounts, "A1", "Alice", initial_deposit=500) == (True, "Account created")
    assert accounts["A1"] == {
        "name": "Alice",
        "type": "savings",
        "balance": 500,
        "active": True,
        "frozen": False,
        "transactions": [],
    }


@pytest.mark.parametrize("account_type, minimum", [
    ("savings", 500),
    ("current", 1000),
    ("fixed_deposit", 5000),
    ("student", 0),
])
def test_create_each_type_at_minimum(account_type, minimum):
    accounts = {}
    assert create_account(accounts, "A1", "Bob", account_type, minimum) == (True, "Account created")
    assert accounts["A1"]["type"] == account_type
    assert accounts["A1"]["balance"] == minimum


@pytest.mark.parametrize("account_type, minimum", [
    ("savings", 500),
    ("current", 1000),
    ("fixed_deposit", 5000),
])
def test_create_below_minimum_rejected(account_type, minimum):
    accounts = {}
    result = create_account(accounts, "A1", "Bob", account_type, minimum - 1)
    assert result == (False, f"Minimum deposit for {account_type} is {minimum}")
    assert accounts == {}


def test_default_deposit_for_savings_fails_minimum():
    assert create_account({}, "A1", "Alice") == (False, "Minimum deposit for savings is 500")


def test_student_with_zero_default_deposit():
    accounts = {}
    assert create_account(accounts, "A1", "Sam", "student") == (True, "Account created")
    assert accounts["A1"]["balance"] == 0


def test_duplicate_account_rejected():
    accounts = {"A1": {"name": "Existing"}}
    assert create_account(accounts, "A1", "New", "student", 0) == (False, "Account already exists")
    assert accounts["A1"] == {"name": "Existing"}


def test_negative_deposit_rejected():
    assert create_account({}, "A1", "X", "student", -1) == (False, "Initial deposit cannot be negative")


def test_negative_deposit_checked_before_type():
    assert create_account({}, "A1", "X", "bogus", -1) == (False, "Initial deposit cannot be negative")


def test_invalid_type_rejected():
    assert create_account({}, "A1", "X", "checking", 10000) == (False, "Invalid account type")


def test_type_is_case_sensitive():
    assert create_account({}, "A1", "X", "Savings", 1000) == (False, "Invalid account type")


def test_transactions_list_is_independent_per_account():
    accounts = {}
    create_account(accounts, "A1", "X", "student", 0)
    create_account(accounts, "A2", "Y", "student", 0)
    accounts["A1"]["transactions"].append("t")
    assert accounts["A2"]["transactions"] == []


def test_float_deposit_above_minimum():
    accounts = {}
    assert create_account(accounts, "A1", "X", "current", 1000.5)[0] is True
    assert accounts["A1"]["balance"] == 1000.5


def test_none_deposit_raises():
    with pytest.raises(TypeError):
        create_account({}, "A1", "X", "savings", None)


def test_none_accounts_raises():
    with pytest.raises(TypeError):
        create_account(None, "A1", "X", "savings", 500)
