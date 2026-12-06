import pytest
from transactions import get_last_n_transactions


def test_get_last_n_transactions_normal():
    history = {
        "acc_1": ["tx1", "tx2", "tx3", "tx4", "tx5"],
    }
    result = get_last_n_transactions(history, "acc_1", n=3)
    assert result == ["tx3", "tx4", "tx5"]


def test_get_last_n_transactions_default_n():
    # Default n is 10. If there are fewer than 10, return all.
    history = {
        "acc_1": [f"tx{i}" for i in range(1, 6)],
    }
    result = get_last_n_transactions(history, "acc_1")
    assert result == ["tx1", "tx2", "tx3", "tx4", "tx5"]


def test_get_last_n_transactions_default_n_exceeds_length():
    # If there are more than 10, return the last 10.
    history = {
        "acc_1": [f"tx{i}" for i in range(1, 15)],
    }
    result = get_last_n_transactions(history, "acc_1")
    assert result == [f"tx{i}" for i in range(5, 15)]


def test_get_last_n_transactions_account_not_found():
    history = {
        "acc_1": ["tx1"],
    }
    result = get_last_n_transactions(history, "acc_999", n=5)
    assert result == []


def test_get_last_n_transactions_empty_history_for_account():
    history = {
        "acc_1": [],
    }
    result = get_last_n_transactions(history, "acc_1", n=5)
    assert result == []


def test_get_last_n_transactions_n_is_zero():
    history = {
        "acc_1": ["tx1", "tx2", "tx3"],
    }
    result = get_last_n_transactions(history, "acc_1", n=0)
    assert result == []


def test_get_last_n_transactions_n_larger_than_list():
    history = {
        "acc_1": ["tx1", "tx2"],
    }
    result = get_last_n_transactions(history, "acc_1", n=10)
    assert result == ["tx1", "tx2"]


def test_get_last_n_transactions_negative_n():
    # In Python slicing, list[-negative_n:] behaves in specific ways,
    # but let's check what the function actually returns for negative n.
    history = {
        "acc_1": ["tx1", "tx2", "tx3"],
    }
    result = get_last_n_transactions(history, "acc_1", n=-1)
    # txns[:-1:] or similar depending on python slice semantics (txns[-(-1):] -> txns[1:])
    assert result == ["tx2", "tx3"]
