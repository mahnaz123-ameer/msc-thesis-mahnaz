import pytest
from staff import calculate_income_tax


def test_calculate_income_tax_negative_salary():
    """Test that negative gross salary returns None."""
    assert calculate_income_tax(-1000) is None
    assert calculate_income_tax(-0.01) is None


def test_calculate_income_tax_zero_salary():
    """Test that zero gross salary results in zero tax."""
    assert calculate_income_tax(0) == 0


def test_calculate_income_tax_first_bracket():
    """Test gross salaries where annual income is <= 300,000 (tax is 0)."""
    # 25,000 * 12 = 300,000 (edge of bracket)
    assert calculate_income_tax(25000) == 0
    # 10,000 * 12 = 120,000
    assert calculate_income_tax(10000) == 0


def test_calculate_income_tax_second_bracket():
    """Test gross salaries where annual income is between 300,001 and 400,000 (5% on excess)."""
    # Annual 360,000 -> Monthly gross = 30,000
    # Excess over 300,000 = 60,000. Tax = 60,000 * 0.05 = 3,000 annual. Monthly = 3,000 / 12 = 250.0
    assert calculate_income_tax(30000) == 250.0

    # Annual 400,000 -> Monthly gross = 400,000 / 12 ≈ 33333.333...
    # Excess = 100,000. Tax = 5,000 annual. Monthly = 5000 / 12 ≈ 416.67
    expected = round((100000 * 0.05) / 12, 2)
    assert calculate_income_tax(400000 / 12) == expected


def test_calculate_income_tax_third_bracket():
    """Test gross salaries where annual income is between 400,001 and 700,000."""
    # Annual 700,000 -> Monthly gross = 700,000 / 12 ≈ 58333.333...
    # Annual Tax = (100000 * 0.05) + (300000 * 0.10) = 5000 + 30000 = 35000
    # Monthly Tax = 35000 / 12 ≈ 2916.67
    expected = round(((100000 * 0.05) + (300000 * 0.10)) / 12, 2)
    assert calculate_income_tax(700000 / 12) == expected

    # Annual 500,000 -> Monthly gross = 500,000 / 12 ≈ 41666.67
    # Annual Tax = (100000 * 0.05) + (100000 * 0.10) = 5000 + 10000 = 15000
    # Monthly Tax = 15000 / 12 = 1250.0
    expected_mid = round(((100000 * 0.05) + (100000 * 0.10)) / 12, 2)
    assert calculate_income_tax(500000 / 12) == expected_mid


def test_calculate_income_tax_fourth_bracket():
    """Test gross salaries where annual income is greater than 700,000."""
    # Annual 1,000,000 -> Monthly gross = 1,000,000 / 12 ≈ 83333.33
    # Annual Tax = (100000 * 0.05) + (300000 * 0.10) + (300000 * 0.15)
    #            = 5000 + 30000 + 45000 = 80000
    # Monthly Tax = 80000 / 12 ≈ 6666.67
    expected = round(((100000 * 0.05) + (300000 * 0.10) + (300000 * 0.15)) / 12, 2)
    assert calculate_income_tax(1000000 / 12) == expected


def test_calculate_income_tax_rounding():
    """Test that the output is properly rounded to 2 decimal places."""
    # Annual 310,000 -> Monthly gross = 310000 / 12 ≈ 25833.333333333332
    # Annual Tax = 10000 * 0.05 = 500
    # Monthly Tax = 500 / 12 = 41.666666666666664 -> rounds to 41.67
    assert calculate_income_tax(310000 / 12) == 41.67
