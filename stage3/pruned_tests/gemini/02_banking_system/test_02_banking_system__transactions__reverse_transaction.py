import pytest
from transactions import reverse_transaction


def test_reverse_debit_transaction():
    history = {
        "acc_1": [
            {"type": "debit", "amount": 100.0, "description": "Initial debit"}
        ]
    }
    success, message = reverse_transaction(history, "acc_1", 0)
    
    assert success is True
    assert message == "Transaction reversed"
    assert len(history["acc_1"]) == 2
    
    reversal = history["acc_1"][1]
    assert reversal["type"] == "credit"
    assert reversal["amount"] == 100.0
    assert reversal["description"] == "Reversal of transaction 0"


def test_reverse_withdrawal_transaction():
    history = {
        "acc_2": [
            {"type": "withdrawal", "amount": 50.0, "description": "ATM withdrawal"}
        ]
    }
    success, message = reverse_transaction(history, "acc_2", 0)
    
    assert success is True
    assert message == "Transaction reversed"
    assert len(history["acc_2"]) == 2
    
    reversal = history["acc_2"][1]
    assert reversal["type"] == "credit"
    assert reversal["amount"] == 50.0


def test_reverse_credit_transaction():
    history = {
        "acc_3": [
            {"type": "credit", "amount": 200.0, "description": "Salary deposit"}
        ]
    }
    success, message = reverse_transaction(history, "acc_3", 0)
    
    assert success is True
    assert message == "Transaction reversed"
    assert len(history["acc_3"]) == 2
    
    reversal = history["acc_3"][1]
    assert reversal["type"] == "debit"
    assert reversal["amount"] == 200.0
    assert reversal["description"] == "Reversal of transaction 0"


def test_reverse_transaction_nonexistent_account():
    history = {}
    success, message = reverse_transaction(history, "missing_acc", 0)
    
    assert success is False
    assert message == "Transaction not found"
    assert "missing_acc" not in history


def test_reverse_transaction_index_out_of_bounds_negative():
    history = {
        "acc_4": [
            {"type": "credit", "amount": 75.0, "description": "Deposit"}
        ]
    }
    success, message = reverse_transaction(history, "acc_4", -1)
    
    assert success is False
    assert message == "Transaction not found"
    assert len(history["acc_4"]) == 1


def test_reverse_transaction_index_out_of_bounds_too_large():
    history = {
        "acc_5": [
            {"type": "credit", "amount": 75.0, "description": "Deposit"}
        ]
    }
    success, message = reverse_transaction(history, "acc_5", 1)
    
    assert success is False
    assert message == "Transaction not found"
    assert len(history["acc_5"]) == 1


def test_reverse_transaction_empty_history_list():
    history = {
        "acc_6": []
    }
    success, message = reverse_transaction(history, "acc_6", 0)
    
    assert success is False
    assert message == "Transaction not found"
    assert history["acc_6"] == []
