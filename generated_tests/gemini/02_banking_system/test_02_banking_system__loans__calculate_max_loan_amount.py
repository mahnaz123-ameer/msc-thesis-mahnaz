import pytest
from loans import calculate_max_loan_amount


@pytest.mark.parametrize(
    "income, credit_score, loan_type, expected",
    [
        # Personal loan multipliers (10)
        (5000, 800, "personal", 5000 * 10 * 1.2),  # Score >= 750 (1.2)
        (5000, 720, "personal", 5000 * 10 * 1.1),  # 700 <= Score < 750 (1.1)
        (5000, 680, "personal", 5000 * 10 * 1.0),  # 650 <= Score < 700 (1.0)
        (5000, 600, "personal", 5000 * 10 * 0.8),  # Score < 650 (0.8)
        
        # Home loan multipliers (60)
        (4000, 750, "home", 4000 * 60 * 1.2),
        
        # Car loan multipliers (24)
        (3000, 700, "car", 3000 * 24 * 1.1),
        
        # Education loan multipliers (36)
        (2500, 650, "education", 2500 * 36 * 1.0),
        
        # Default/Unknown loan type (defaults to multiplier 10)
        (5000, 750, "unknown_type", 5000 * 10 * 1.2),
    ],
)
def test_calculate_max_loan_amount_normal_cases(income, credit_score, loan_type, expected):
    assert calculate_max_loan_amount(income, credit_score, loan_type) == expected


def test_calculate_max_loan_amount_default_loan_type():
    # Test that loan_type defaults to "personal"
    income = 5000
    credit_score = 650
    expected = 5000 * 10 * 1.0
    assert calculate_max_loan_amount(income, credit_score) == expected


@pytest.mark.parametrize(
    "income, credit_score, loan_type",
    [
        (0, 750, "personal"),
        (-1000, 700, "home"),
        (-0.01, 800, "car"),
    ],
)
def test_calculate_max_loan_amount_invalid_income(income, credit_score, loan_type):
    assert calculate_max_loan_amount(income, credit_score, loan_type) is None


@pytest.mark.parametrize(
    "credit_score",
    [
        750,  # Exact boundary for top tier
        700,  # Exact boundary for second tier
        650,  # Exact boundary for third tier
        649,  # Just below third tier
        850,  # High score
        300,  # Low score
    ],
)
def test_calculate_max_loan_amount_credit_score_boundaries(credit_score):
    income = 1000
    result = calculate_max_loan_amount(income, credit_score, "personal")
    assert result is not None
    assert result > 0
