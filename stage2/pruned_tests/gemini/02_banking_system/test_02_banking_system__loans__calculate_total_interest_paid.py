from unittest.mock import patch
import pytest
from loans import calculate_total_interest_paid


@patch("loans.calculate_total_repayment")
def test_calculate_total_interest_paid_normal(mock_calculate_repayment):
    # Total repayment is 120,000, principal is 100,000, tenure is 12 months
    mock_calculate_repayment.return_value = 120000.0
    result = calculate_total_interest_paid(
        principal=100000.0, emi=10000.0, tenure_months=12
    )
    mock_calculate_repayment.assert_called_once_with(10000.0, 12)
    assert result == 20000.0


@patch("loans.calculate_total_repayment")
def test_calculate_total_interest_paid_rounding(mock_calculate_repayment):
    # Testing floating point rounding to 2 decimal places
    mock_calculate_repayment.return_value = 111111.115
    result = calculate_total_interest_paid(
        principal=100000.0, emi=9259.259, tenure_months=12
    )
    assert result == 11111.12


@patch("loans.calculate_total_repayment")
def test_calculate_total_interest_paid_zero_interest(mock_calculate_repayment):
    mock_calculate_repayment.return_value = 100000.0
    result = calculate_total_interest_paid(
        principal=100000.0, emi=8333.33, tenure_months=12
    )
    assert result == 0.0


@patch("loans.calculate_total_repayment")
def test_calculate_total_interest_paid_invalid_repayment(
    mock_calculate_repayment,
):
    # If calculate_total_repayment returns None (invalid inputs handled internally)
    mock_calculate_repayment.return_value = None
    result = calculate_total_interest_paid(
        principal=100000.0, emi=-1000.0, tenure_months=12
    )
    assert result is None


@patch("loans.calculate_total_repayment")
def test_calculate_total_interest_paid_edge_cases(mock_calculate_repayment):
    # Zero principal, zero EMI, zero tenure
    mock_calculate_repayment.return_value = 0.0
    result = calculate_total_interest_paid(
        principal=0.0, emi=0.0, tenure_months=0
    )
    assert result == 0.0
