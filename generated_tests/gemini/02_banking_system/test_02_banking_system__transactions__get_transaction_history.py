import pytest
from transactions import get_transaction_history


def test_get_transaction_history_normal():
    """Test retrieving history for an account that exists with transactions."""
    history = {
        "acc_123": ["deposit_100", "withdraw_50"],
        "acc_456": ["deposit_200"]
    }
    result = get_transaction_history(history, "acc_123")
    assert result == ["deposit_100", "withdraw_50"]


def test_get_transaction_history_empty_list():
    """Test retrieving history for an account that exists but has no transactions."""
    history = {
        "acc_123": []
    }
    result = get_transaction_history(history, "acc_123")
    assert result == []


def test_get_transaction_history_account_not_found():
    """Test retrieving history for an account ID that is not in the history dictionary."""
    history = {
        "acc_123": ["deposit_100"]
    }
    result = get_transaction_history(history, "acc_999")
    assert result == []


def test_get_transaction_history_empty_history():
    """Test retrieving history from an empty history dictionary."""
    history = {}
    result = get_transaction_history(history, "acc_123")
    assert result == []


def test_get_transaction_history_none_account_id():
    """Test retrieving history when account_id is None."""
    history = {
        None: ["deposit_50"]
    }
    result = get_transaction_history(history, None)
    assert result == ["deposit_50"]


def test_get_transaction_history_invalid_history_type():
    """Test that passing a non-dictionary (or something lacking .get) raises an AttributeError."""
    with pytest.raises(AttributeError):
        get_transaction_history(["not_a_dict"], "acc_123")
