import pytest
from transactions import calculate_total_credits


def test_calculate_total_credits_normal_case():
    history = {
        "acc_1": [
            {"type": "deposit", "amount": 100},
            {"type": "withdrawal", "amount": 50},
            {"type": "transfer_in", "amount": 200},
            {"type": "transfer_out", "amount": 30},
            {"type": "credit", "amount": 500},
        ]
    }
    assert calculate_total_credits(history, "acc_1") == 800


def test_calculate_total_credits_no_matching_types():
    history = {
        "acc_2": [
            {"type": "withdrawal", "amount": 100},
            {"type": "transfer_out", "amount": 50},
            {"type": "fee", "amount": 10},
        ]
    }
    assert calculate_total_credits(history, "acc_2") == 0


def test_calculate_total_credits_account_not_found():
    history = {
        "acc_1": [
            {"type": "deposit", "amount": 100},
        ]
    }
    assert calculate_total_credits(history, "non_existent_acc") == 0


def test_calculate_total_credits_empty_history():
    history = {}
    assert calculate_total_credits(history, "acc_1") == 0


def test_calculate_total_credits_empty_transaction_list():
    history = {
        "acc_1": []
    }
    assert calculate_total_credits(history, "acc_1") == 0


def test_calculate_total_credits_with_floats():
    history = {
        "acc_1": [
            {"type": "deposit", "amount": 10.50},
            {"type": "transfer_in", "amount": 20.25},
        ]
    }
    assert calculate_total_credits(history, "acc_1") == pytest.approx(30.75)


def test_calculate_total_credits_case_sensitivity():
    # The function checks explicitly for ("deposit", "transfer_in", "credit")
    # Mixed case should not match unless specified by the function logic.
    history = {
        "acc_1": [
            {"type": "DEPOSIT", "amount": 100},
            {"type": "Transfer_In", "amount": 200},
            {"type": "CREDIT", "amount": 300},
        ]
    }
    assert calculate_total_credits(history, "acc_1") == 0
