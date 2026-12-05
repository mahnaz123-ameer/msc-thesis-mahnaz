import pytest
from transactions import add_transaction


def test_add_transaction_success_new_account():
    history = {}
    success, message = add_transaction(history, "acc_1", "deposit", 100.0, "Initial deposit")
    
    assert success is True
    assert message == "Transaction recorded"
    assert "acc_1" in history
    assert len(history["acc_1"]) == 1
    assert history["acc_1"][0] == {
        "type": "deposit",
        "amount": 100.0,
        "description": "Initial deposit",
    }


def test_add_transaction_success_existing_account():
    history = {"acc_1": [{"type": "deposit", "amount": 50.0, "description": "First"}]}
    success, message = add_transaction(history, "acc_1", "withdrawal", 20.0, "ATM withdrawal")
    
    assert success is True
    assert message == "Transaction recorded"
    assert len(history["acc_1"]) == 2
    assert history["acc_1"][1] == {
        "type": "withdrawal",
        "amount": 20.0,
        "description": "ATM withdrawal",
    }


def test_add_transaction_default_description():
    history = {}
    success, message = add_transaction(history, "acc_2", "deposit", 500.0)
    
    assert success is True
    assert message == "Transaction recorded"
    assert history["acc_2"][0]["description"] == ""


def test_add_transaction_zero_amount():
    history = {}
    success, message = add_transaction(history, "acc_1", "deposit", 0.0, "Zero deposit")
    
    assert success is False
    assert message == "Amount must be positive"
    # Even though amount is invalid, the account gets initialized in history based on current implementation
    assert "acc_1" in history
    assert len(history["acc_1"]) == 0


def test_add_transaction_negative_amount():
    history = {}
    success, message = add_transaction(history, "acc_1", "deposit", -50.0, "Negative deposit")
    
    assert success is False
    assert message == "Amount must be positive"
    assert "acc_1" in history
    assert len(history["acc_1"]) == 0
