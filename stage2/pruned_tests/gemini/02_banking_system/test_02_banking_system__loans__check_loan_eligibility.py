import pytest
from loans import check_loan_eligibility


def test_loan_eligibility_success():
    """Test normal case where applicant meets all criteria."""
    is_eligible, message = check_loan_eligibility(
        monthly_income=5000, existing_debt=1000, credit_score=700, age=30
    )
    assert is_eligible is True
    assert message == "Eligible for loan"


def test_age_too_young():
    """Test edge case where age is below the minimum (21)."""
    is_eligible, message = check_loan_eligibility(
        monthly_income=5000, existing_debt=1000, credit_score=700, age=20
    )
    assert is_eligible is False
    assert message == "Age must be between 21 and 65"


def test_age_too_old():
    """Test edge case where age exceeds the maximum (65)."""
    is_eligible, message = check_loan_eligibility(
        monthly_income=5000, existing_debt=1000, credit_score=700, age=66
    )
    assert is_eligible is False
    assert message == "Age must be between 21 and 65"


def test_age_boundary_minimum():
    """Test boundary condition where age is exactly 21."""
    is_eligible, message = check_loan_eligibility(
        monthly_income=5000, existing_debt=1000, credit_score=700, age=21
    )
    assert is_eligible is True
    assert message == "Eligible for loan"


def test_age_boundary_maximum():
    """Test boundary condition where age is exactly 65."""
    is_eligible, message = check_loan_eligibility(
        monthly_income=5000, existing_debt=1000, credit_score=700, age=65
    )
    assert is_eligible is True
    assert message == "Eligible for loan"


def test_credit_score_too_low():
    """Test case where credit score is below the minimum threshold (600)."""
    is_eligible, message = check_loan_eligibility(
        monthly_income=5000, existing_debt=1000, credit_score=599, age=30
    )
    assert is_eligible is False
    assert message == "Credit score too low (minimum 600)"


def test_credit_score_boundary():
    """Test boundary condition where credit score is exactly 600."""
    is_eligible, message = check_loan_eligibility(
        monthly_income=5000, existing_debt=1000, credit_score=600, age=30
    )
    assert is_eligible is True
    assert message == "Eligible for loan"


def test_invalid_income_zero():
    """Test case where monthly income is zero."""
    is_eligible, message = check_loan_eligibility(
        monthly_income=0, existing_debt=0, credit_score=700, age=30
    )
    assert is_eligible is False
    assert message == "Invalid income"


def test_invalid_income_negative():
    """Test case where monthly income is negative."""
    is_eligible, message = check_loan_eligibility(
        monthly_income=-1000, existing_debt=0, credit_score=700, age=30
    )
    assert is_eligible is False
    assert message == "Invalid income"


def test_debt_to_income_ratio_too_high():
    """Test case where debt-to-income ratio exceeds 50%."""
    # Income = 4000, Debt = 2500 -> Ratio = 62.5%
    is_eligible, message = check_loan_eligibility(
        monthly_income=4000, existing_debt=2500, credit_score=700, age=30
    )
    assert is_eligible is False
    assert message == "Debt-to-income ratio too high"


def test_debt_to_income_ratio_boundary():
    """Test boundary condition where debt-to-income ratio is exactly 50%."""
    # Income = 4000, Debt = 2000 -> Ratio = 50.0%
    is_eligible, message = check_loan_eligibility(
        monthly_income=4000, existing_debt=2000, credit_score=700, age=30
    )
    assert is_eligible is True
    assert message == "Eligible for loan"
