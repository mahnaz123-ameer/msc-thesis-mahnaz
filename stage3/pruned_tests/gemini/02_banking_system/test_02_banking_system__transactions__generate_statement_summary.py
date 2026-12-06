from unittest.mock import patch
import pytest
from transactions import generate_statement_summary


@patch("transactions.calculate_total_credits")
@patch("transactions.calculate_total_debits")
@patch("transactions.get_transaction_count")
def test_generate_statement_summary_normal(
    mock_get_count, mock_calc_debits, mock_calc_credits
):
    # Setup mock return values for normal case
    mock_calc_credits.return_value = 1500.50
    mock_calc_debits.return_value = 200.25
    mock_get_count.return_value = 5

    history = [
        {"account_id": "acc_1", "type": "credit", "amount": 1000.00},
        {"account_id": "acc_1", "type": "credit", "amount": 500.50},
        {"account_id": "acc_1", "type": "debit", "amount": 200.25},
    ]
    account_id = "acc_1"

    summary = generate_statement_summary(history, account_id)

    mock_calc_credits.assert_called_once_with(history, account_id)
    mock_calc_debits.assert_called_once_with(history, account_id)
    mock_get_count.assert_called_once_with(history, account_id)

    assert summary == {
        "total_credits": 1500.50,
        "total_debits": 200.25,
        "net_flow": 1300.25,
        "transaction_count": 5,
    }


@patch("transactions.calculate_total_credits")
@patch("transactions.calculate_total_debits")
@patch("transactions.get_transaction_count")
def test_generate_statement_summary_zero_transactions(
    mock_get_count, mock_calc_debits, mock_calc_credits
):
    # Setup mock return values for empty history/zero transactions
    mock_calc_credits.return_value = 0.0
    mock_calc_debits.return_value = 0.0
    mock_get_count.return_value = 0

    history = []
    account_id = "acc_2"

    summary = generate_statement_summary(history, account_id)

    assert summary == {
        "total_credits": 0.0,
        "total_debits": 0.0,
        "net_flow": 0.0,
        "transaction_count": 0,
    }


@patch("transactions.calculate_total_credits")
@patch("transactions.calculate_total_debits")
@patch("transactions.get_transaction_count")
def test_generate_statement_summary_negative_net_flow(
    mock_get_count, mock_calc_debits, mock_calc_credits
):
    # Setup mock return values where debits exceed credits (negative net flow)
    mock_calc_credits.return_value = 100.00
    mock_calc_debits.return_value = 450.75
    mock_get_count.return_value = 2

    history = [
        {"account_id": "acc_3", "type": "credit", "amount": 100.00},
        {"account_id": "acc_3", "type": "debit", "amount": 450.75},
    ]
    account_id = "acc_3"

    summary = generate_statement_summary(history, account_id)

    assert summary == {
        "total_credits": 100.00,
        "total_debits": 450.75,
        "net_flow": -350.75,
        "transaction_count": 2,
    }


@patch("transactions.calculate_total_credits")
@patch("transactions.calculate_total_debits")
@patch("transactions.get_transaction_count")
def test_generate_statement_summary_floating_point_rounding(
    mock_get_count, mock_calc_debits, mock_calc_credits
):
    # Setup mock values prone to floating point precision issues (e.g., 0.1 + 0.2)
    mock_calc_credits.return_value = 0.3
    mock_calc_debits.return_value = 0.1
    mock_get_count.return_value = 2

    history = []
    account_id = "acc_4"

    summary = generate_statement_summary(history, account_id)

    # 0.3 - 0.1 = 0.19999999999999998 without round(..., 2)
    assert summary["net_flow"] == 0.2


@patch("transactions.calculate_total_credits")
@patch("transactions.calculate_total_debits")
@patch("transactions.get_transaction_count")
def test_generate_statement_summary_invalid_account_id(
    mock_get_count, mock_calc_debits, mock_calc_credits
):
    # Edge case: Account ID does not exist in history, helper functions return zero/empty equivalents
    mock_calc_credits.return_value = 0.0
    mock_calc_debits.return_value = 0.0
    mock_get_count.return_value = 0

    history = [{"account_id": "acc_valid", "type": "credit", "amount": 50.0}]
    invalid_account_id = "acc_nonexistent"

    summary = generate_statement_summary(history, invalid_account_id)

    assert summary == {
        "total_credits": 0.0,
        "total_debits": 0.0,
        "net_flow": 0.0,
        "transaction_count": 0,
    }
