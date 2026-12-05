import pytest
from loans import check_loan_eligibility


def test_eligible_applicant():
    assert check_loan_eligibility(50000, 10000, 700, 30) == (True, "Eligible for loan")


def test_no_existing_debt():
    assert check_loan_eligibility(50000, 0, 650, 40) == (True, "Eligible for loan")


def test_age_lower_boundary_ok():
    assert check_loan_eligibility(50000, 0, 700, 21)[0] is True


def test_age_upper_boundary_ok():
    assert check_loan_eligibility(50000, 0, 700, 65)[0] is True


def test_age_too_young():
    assert check_loan_eligibility(50000, 0, 700, 20) == (False, "Age must be between 21 and 65")


def test_age_too_old():
    assert check_loan_eligibility(50000, 0, 700, 66) == (False, "Age must be between 21 and 65")


def test_credit_score_boundary_ok():
    assert check_loan_eligibility(50000, 0, 600, 30)[0] is True


def test_credit_score_too_low():
    assert check_loan_eligibility(50000, 0, 599, 30) == (False, "Credit score too low (minimum 600)")


def test_zero_income():
    assert check_loan_eligibility(0, 0, 700, 30) == (False, "Invalid income")


def test_negative_income():
    assert check_loan_eligibility(-100, 0, 700, 30) == (False, "Invalid income")


def test_dti_exactly_50_ok():
    assert check_loan_eligibility(10000, 5000, 700, 30) == (True, "Eligible for loan")


def test_dti_above_50():
    assert check_loan_eligibility(10000, 5001, 700, 30) == (False, "Debt-to-income ratio too high")


def test_age_checked_before_credit():
    assert check_loan_eligibility(50000, 0, 100, 18)[1] == "Age must be between 21 and 65"


def test_credit_checked_before_income():
    assert check_loan_eligibility(0, 0, 500, 30)[1] == "Credit score too low (minimum 600)"


def test_none_age_raises():
    with pytest.raises(TypeError):
        check_loan_eligibility(50000, 0, 700, None)


def test_string_income_raises():
    with pytest.raises(TypeError):
        check_loan_eligibility("50000", 0, 700, 30)
