import pytest
from account import create_account


def test_create_account_success_default_type():
    accounts = {}
    success, message = create_account(accounts, "ACC001", "Alice", initial_deposit=500)
    assert success is True
    assert message == "Account created"
    assert "ACC001" in accounts
    assert accounts["ACC001"]["name"] == "Alice"
    assert accounts["ACC001"]["type"] == "savings"
    assert accounts["ACC001"]["balance"] == 500
    assert accounts["ACC001"]["active"] is True
    assert accounts["ACC001"]["frozen"] is False
    assert accounts["ACC001"]["transactions"] == []


@pytest.mark.parametrize(
    "account_type,initial_deposit",
    [
        ("savings", 500),
        ("current", 1000),
        ("fixed_deposit", 5000),
        ("student", 0),
        ("student", 100),
    ],
)
def test_create_account_success_various_types(account_type, initial_deposit):
    accounts = {}
    success, message = create_account(
        accounts, "ACC123", "Bob", account_type=account_type, initial_deposit=initial_deposit
    )
    assert success is True
    assert message == "Account created"
    assert accounts["ACC123"]["type"] == account_type
    assert accounts["ACC123"]["balance"] == initial_deposit


def test_create_account_already_exists():
    accounts = {"ACC001": {"name": "Alice"}}
    success, message = create_account(accounts, "ACC001", "Bob", initial_deposit=500)
    assert success is False
    assert message == "Account already exists"
    # Ensure existing account was not overwritten
    assert accounts["ACC001"]["name"] == "Alice"


def test_create_account_negative_deposit():
    accounts = {}
    success, message = create_account(accounts, "ACC001", "Alice", initial_deposit=-10)
    assert success is False
    assert message == "Initial deposit cannot be negative"
    assert "ACC001" not in accounts


def test_create_account_invalid_account_type():
    accounts = {}
    success, message = create_account(accounts, "ACC001", "Alice", account_type="crypto", initial_deposit=500)
    assert success is False
    assert message == "Invalid account type"
    assert "ACC001" not in accounts


@pytest.mark.parametrize(
    "account_type,initial_deposit,expected_min",
    [
        ("savings", 499, 500),
        ("current", 999, 1000),
        ("fixed_deposit", 4999, 5000),
        ("student", -1, 0),  # Handled by negative check earlier if < 0, but if 0 is min, let's test just below min for others
    ],
)
def test_create_account_below_minimum_deposit(account_type, initial_deposit, expected_min):
    accounts = {}
    success, message = create_account(
        accounts, "ACC001", "Alice", account_type=account_type, initial_deposit=initial_deposit
    )
    assert success is False
    assert message == f"Minimum deposit for {account_type} is {expected_min}"
    assert "ACC001" not in accounts
