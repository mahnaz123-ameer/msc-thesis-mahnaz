import pytest
from transactions import get_transaction_count


def test_get_transaction_count_normal():
    """Test counting transactions for an account with multiple entries."""
    history = {
        "acc_1": [
            {"id": 1, "amount": 100},
            {"id": 2, "amount": -50},
            {"id": 3, "amount": 200},
        ],
        "acc_2": [{"id": 4, "amount": 500}],
    }
    assert get_transaction_count(history, "acc_1") == 3
    assert get_transaction_count(history, "acc_2") == 1


def test_get_transaction_count_empty_account_list():
    """Test counting transactions for an account with an empty list."""
    history = {
        "acc_1": [],
    }
    assert get_transaction_count(history, "acc_1") == 0


def test_get_transaction_count_account_not_found():
    """Test counting transactions for an account ID that does not exist in history."""
    history = {
        "acc_1": [{"id": 1, "amount": 100}],
    }
    assert get_transaction_count(history, "non_existent_acc") == 0


def test_get_transaction_count_empty_history():
    """Test counting transactions when the history dictionary is empty."""
    history = {}
    assert get_transaction_count(history, "acc_1") == 0


def test_get_transaction_count_invalid_history_type():
    """Test that calling .get() on a non-dictionary history raises an AttributeError."""
    with pytest.raises(AttributeError):
        get_transaction_count(["not_a_dict"], "acc_1")


def test_get_transaction_count_none_inputs():
    """Test behavior when inputs are None, expecting appropriate exceptions."""
    with pytest.raises(AttributeError):
        get_transaction_count(None, "acc_1")
