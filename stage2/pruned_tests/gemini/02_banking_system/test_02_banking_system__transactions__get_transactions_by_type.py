import pytest
from transactions import get_transactions_by_type


def test_get_transactions_by_type_normal():
    history = {
        "acc_1": [
            {"id": 1, "type": "deposit", "amount": 100},
            {"id": 2, "type": "withdrawal", "amount": 50},
            {"id": 3, "type": "deposit", "amount": 200},
        ],
        "acc_2": [
            {"id": 4, "type": "deposit", "amount": 500}
        ]
    }
    
    result = get_transactions_by_type(history, "acc_1", "deposit")
    
    assert result == [
        {"id": 1, "type": "deposit", "amount": 100},
        {"id": 3, "type": "deposit", "amount": 200},
    ]


def test_get_transactions_by_type_single_match():
    history = {
        "acc_1": [
            {"id": 1, "type": "deposit", "amount": 100},
            {"id": 2, "type": "withdrawal", "amount": 50},
        ]
    }
    
    result = get_transactions_by_type(history, "acc_1", "withdrawal")
    
    assert result == [
        {"id": 2, "type": "withdrawal", "amount": 50}
    ]


def test_get_transactions_by_type_no_matches():
    history = {
        "acc_1": [
            {"id": 1, "type": "deposit", "amount": 100},
            {"id": 2, "type": "deposit", "amount": 200},
        ]
    }
    
    result = get_transactions_by_type(history, "acc_1", "withdrawal")
    
    assert result == []


def test_get_transactions_by_type_account_not_found():
    history = {
        "acc_1": [
            {"id": 1, "type": "deposit", "amount": 100},
        ]
    }
    
    result = get_transactions_by_type(history, "non_existent_acc", "deposit")
    
    assert result == []


def test_get_transactions_by_type_empty_history():
    history = {}
    
    result = get_transactions_by_type(history, "acc_1", "deposit")
    
    assert result == []


def test_get_transactions_by_type_empty_transaction_list():
    history = {
        "acc_1": []
    }
    
    result = get_transactions_by_type(history, "acc_1", "deposit")
    
    assert result == []
