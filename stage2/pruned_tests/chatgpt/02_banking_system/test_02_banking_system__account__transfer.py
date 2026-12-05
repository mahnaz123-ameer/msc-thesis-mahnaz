import pytest

from account import transfer


def create_accounts():
    return {
        101: {
            "balance": 1000.0,
            "active": True,
            "frozen": False,
            "transactions": [],
        },
        102: {
            "balance": 500.0,
            "active": True,
            "frozen": False,
            "transactions": [],
        },
    }


def test_transfer_successfully():
    accounts = create_accounts()

    result = transfer(accounts, 101, 102, 200)

    assert result == (True, "Transfer successful")
    assert accounts[101]["balance"] == 800.0
    assert accounts[102]["balance"] == 700.0


def test_transfer_updates_sender_transaction_history():
    accounts = create_accounts()

    transfer(accounts, 101, 102, 200)

    assert ("transfer_out", 200) in accounts[101]["transactions"]


def test_transfer_updates_receiver_transaction_history():
    accounts = create_accounts()

    transfer(accounts, 101, 102, 200)

    assert ("transfer_in", 200) in accounts[102]["transactions"]


def test_transfer_full_balance():
    accounts = create_accounts()

    result = transfer(accounts, 101, 102, 1000)

    assert result == (True, "Transfer successful")
    assert accounts[101]["balance"] == 0
    assert accounts[102]["balance"] == 1500


def test_transfer_small_amount():
    accounts = create_accounts()

    result = transfer(accounts, 101, 102, 0.01)

    assert result == (True, "Transfer successful")
    assert accounts[101]["balance"] == 999.99
    assert accounts[102]["balance"] == 500.01


def test_transfer_account_not_found():
    accounts = create_accounts()

    result = transfer(accounts, 999, 102, 100)

    assert result == (False, "Account not found")


def test_transfer_receiver_account_not_found():
    accounts = create_accounts()

    result = transfer(accounts, 101, 999, 100)

    assert result == (False, "Account not found")


def test_transfer_both_accounts_not_found():
    accounts = create_accounts()

    result = transfer(accounts, 999, 888, 100)

    assert result == (False, "Account not found")


def test_transfer_from_closed_sender_account():
    accounts = create_accounts()
    accounts[101]["active"] = False

    result = transfer(accounts, 101, 102, 100)

    assert result == (False, "One or both accounts are closed")


def test_transfer_to_closed_receiver_account():
    accounts = create_accounts()
    accounts[102]["active"] = False

    result = transfer(accounts, 101, 102, 100)

    assert result == (False, "One or both accounts are closed")


def test_transfer_when_both_accounts_are_closed():
    accounts = create_accounts()
    accounts[101]["active"] = False
    accounts[102]["active"] = False

    result = transfer(accounts, 101, 102, 100)

    assert result == (False, "One or both accounts are closed")


def test_transfer_from_frozen_sender_account():
    accounts = create_accounts()
    accounts[101]["frozen"] = True

    result = transfer(accounts, 101, 102, 100)

    assert result == (False, "Sender account is frozen")


def test_transfer_to_frozen_receiver_account():
    accounts = create_accounts()
    accounts[102]["frozen"] = True

    result = transfer(accounts, 101, 102, 100)

    assert result == (True, "Transfer successful")


def test_transfer_with_insufficient_balance():
    accounts = create_accounts()

    result = transfer(accounts, 101, 102, 1500)

    assert result == (False, "Insufficient balance")
    assert accounts[101]["balance"] == 1000.0
    assert accounts[102]["balance"] == 500.0


def test_transfer_with_zero_amount():
    accounts = create_accounts()

    result = transfer(accounts, 101, 102, 0)

    assert result == (False, "Transfer amount must be positive")


@pytest.mark.parametrize("amount", [-1, -100, -0.01])
def test_transfer_with_negative_amount(amount):
    accounts = create_accounts()

    result = transfer(accounts, 101, 102, amount)

    assert result == (False, "Transfer amount must be positive")


def test_transfer_with_exact_available_balance():
    accounts = create_accounts()
    accounts[101]["balance"] = 500

    result = transfer(accounts, 101, 102, 500)

    assert result == (True, "Transfer successful")
    assert accounts[101]["balance"] == 0
    assert accounts[102]["balance"] == 1000


def test_transfer_does_not_modify_balances_on_failure():
    accounts = create_accounts()
    accounts[101]["frozen"] = True

    original_sender_balance = accounts[101]["balance"]
    original_receiver_balance = accounts[102]["balance"]

    transfer(accounts, 101, 102, 100)

    assert accounts[101]["balance"] == original_sender_balance
    assert accounts[102]["balance"] == original_receiver_balance


def test_transfer_does_not_update_transactions_on_failure():
    accounts = create_accounts()

    transfer(accounts, 101, 102, 2000)

    assert accounts[101]["transactions"] == []
    assert accounts[102]["transactions"] == []


def test_multiple_successful_transfers():
    accounts = create_accounts()

    result1 = transfer(accounts, 101, 102, 100)
    result2 = transfer(accounts, 101, 102, 200)

    assert result1 == (True, "Transfer successful")
    assert result2 == (True, "Transfer successful")
    assert accounts[101]["balance"] == 700
    assert accounts[102]["balance"] == 800
    assert len(accounts[101]["transactions"]) == 2
    assert len(accounts[102]["transactions"]) == 2


def test_transfer_between_same_account():
    accounts = create_accounts()

    result = transfer(accounts, 101, 101, 100)

    assert result == (True, "Transfer successful")
    assert accounts[101]["balance"] == 1000.0
    assert ("transfer_out", 100) in accounts[101]["transactions"]
    assert ("transfer_in", 100) in accounts[101]["transactions"]


def test_transfer_with_integer_amount():
    accounts = create_accounts()

    result = transfer(accounts, 101, 102, 100)

    assert result == (True, "Transfer successful")
    assert accounts[101]["balance"] == 900.0


def test_transfer_with_float_amount():
    accounts = create_accounts()

    result = transfer(accounts, 101, 102, 250.50)

    assert result == (True, "Transfer successful")
    assert accounts[101]["balance"] == 749.50
    assert accounts[102]["balance"] == 750.50


@pytest.mark.parametrize("amount", ["100", None, [], {}])
def test_transfer_with_invalid_amount_type(amount):
    accounts = create_accounts()

    with pytest.raises(TypeError):
        transfer(accounts, 101, 102, amount)


def test_transfer_preserves_existing_transactions():
    accounts = create_accounts()
    accounts[101]["transactions"].append(("deposit", 500))
    accounts[102]["transactions"].append(("withdrawal", 100))

    transfer(accounts, 101, 102, 200)

    assert ("deposit", 500) in accounts[101]["transactions"]
    assert ("withdrawal", 100) in accounts[102]["transactions"]
    assert ("transfer_out", 200) in accounts[101]["transactions"]
    assert ("transfer_in", 200) in accounts[102]["transactions"]


def test_transfer_does_not_change_other_accounts():
    accounts = create_accounts()
    accounts[103] = {
        "balance": 300,
        "active": True,
        "frozen": False,
        "transactions": [],
    }

    transfer(accounts, 101, 102, 200)

    assert accounts[103]["balance"] == 300
    assert accounts[103]["transactions"] == []


def test_transfer_preserves_total_balance():
    accounts = create_accounts()
    total_before = sum(account["balance"] for account in accounts.values())

    result = transfer(accounts, 101, 102, 300)

    total_after = sum(account["balance"] for account in accounts.values())

    assert result == (True, "Transfer successful")
    assert total_before == total_after


def test_transfer_with_empty_accounts():
    accounts = {}

    result = transfer(accounts, 101, 102, 100)

    assert result == (False, "Account not found")


def test_transfer_with_boolean_amount():
    accounts = create_accounts()

    result = transfer(accounts, 101, 102, True)

    assert result == (True, "Transfer successful")
    assert accounts[101]["balance"] == 999.0
    assert accounts[102]["balance"] == 501.0
