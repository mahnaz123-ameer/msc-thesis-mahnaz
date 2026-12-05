import pytest
from loans import get_loan_summary


def test_get_loan_summary_normal_case():
    # Test a typical standard loan calculation
    # Principal: 120,000, Annual Rate: 10% (0.10), Tenure: 12 months
    # EMI calculation typically yields around 10,549.93 for these values
    summary = get_loan_summary(120000, 10.0, 12)
    
    assert summary is not None
    assert summary["principal"] == 120000
    assert summary["annual_rate"] == 10.0
    assert summary["tenure_months"] == 12
    assert isinstance(summary["emi"], (int, float))
    assert isinstance(summary["total_repayment"], (int, float))
    assert isinstance(summary["total_interest"], (int, float))
    assert summary["total_repayment"] > summary["principal"]
    assert summary["total_interest"] > 0


def test_get_loan_summary_zero_interest():
    # Test edge case where interest rate is 0%
    summary = get_loan_summary(120000, 0.0, 12)
    
    assert summary is not None
    assert summary["principal"] == 120000
    assert summary["annual_rate"] == 0.0
    assert summary["tenure_months"] == 12
    assert summary["emi"] == 10000.0
    assert summary["total_repayment"] == 120000.0
    assert summary["total_interest"] == 0.0


def test_get_loan_summary_zero_principal():
    # Test edge case where principal is 0
    summary = get_loan_summary(0, 5.0, 12)
    
    assert summary is not None
    assert summary["principal"] == 0
    assert summary["emi"] == 0.0
    assert summary["total_repayment"] == 0.0
    assert summary["total_interest"] == 0.0


def test_get_loan_summary_invalid_inputs():
    # Test invalid inputs that should cause internal calculate_emi to return None
    # Negative principal
    assert get_loan_summary(-100000, 5.0, 12) is None
    
    # Negative tenure
    assert get_loan_summary(100000, 5.0, -12) is None

    # Zero tenure (division by zero in EMI calculation)
    assert get_loan_summary(100000, 5.0, 0) is None

    # Negative interest rate (if unsupported by underlying calculation)
    assert get_loan_summary(100000, -5.0, 12) is None
