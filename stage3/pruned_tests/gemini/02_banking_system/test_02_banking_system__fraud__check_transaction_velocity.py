import pytest
from fraud import check_transaction_velocity


def test_velocity_below_limit():
    # Fewer transactions than max_count
    transactions = {
        "acc_1": [1000, 1001, 1002]
    }
    assert check_transaction_velocity(transactions, "acc_1", time_window_minutes=10, max_count=5) is False


def test_velocity_at_limit():
    # Exactly max_count transactions
    transactions = {
        "acc_1": [1000, 1001, 1002, 1003, 1004]
    }
    assert check_transaction_velocity(transactions, "acc_1", time_window_minutes=10, max_count=5) is True


def test_velocity_above_limit():
    # More transactions than max_count
    transactions = {
        "acc_1": [999, 1000, 1001, 1002, 1003, 1004]
    }
    # Function slices [-max_count:], so if length >= max_count, it returns True
    assert check_transaction_velocity(transactions, "acc_1", time_window_minutes=10, max_count=5) is True


def test_account_not_found():
    # Account ID does not exist in transactions dictionary
    transactions = {
        "acc_2": [1000, 1001]
    }
    assert check_transaction_velocity(transactions, "acc_1", time_window_minutes=10, max_count=5) is False


def test_empty_transactions_list():
    # Account exists but has an empty list of transactions
    transactions = {
        "acc_1": []
    }
    assert check_transaction_velocity(transactions, "acc_1", time_window_minutes=10, max_count=5) is False


def test_zero_max_count():
    # Edge case where max_count is 0
    transactions = {
        "acc_1": [1000]
    }
    # len(recent) will be 1, which is >= 0
    assert check_transaction_velocity(transactions, "acc_1", time_window_minutes=10, max_count=0) is True


def test_empty_transactions_dict():
    # Entire transactions dictionary is empty
    transactions = {}
    assert check_transaction_velocity(transactions, "acc_1", time_window_minutes=10, max_count=5) is False
