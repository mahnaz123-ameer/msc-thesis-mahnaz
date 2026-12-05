import pytest
from staff import calculate_gross_salary


def test_calculate_gross_salary_default_parameters():
    # basic_salary = 10000
    # house (30%) = 3000
    # medical (10%) = 1000
    # transport = 2000
    # total = 10000 + 3000 + 1000 + 2000 = 16000
    assert calculate_gross_salary(10000) == 16000.0


def test_calculate_gross_salary_custom_percentages():
    # basic_salary = 20000
    # house (20%) = 4000
    # medical (15%) = 3000
    # transport = 1500
    # total = 20000 + 4000 + 3000 + 1500 = 28500
    assert calculate_gross_salary(20000, house_allowance_pct=20, medical_allowance_pct=15, transport_allowance=1500) == 28500.0


def test_calculate_gross_salary_floating_point_rounding():
    # basic_salary = 12345.67
    # house (30%) = 3703.701
    # medical (10%) = 1234.567
    # transport = 2000
    # sum = 19283.938 -> rounded to 2 decimal places -> 19283.94
    assert calculate_gross_salary(12345.67) == 19283.94


def test_calculate_gross_salary_zero_basic_salary():
    assert calculate_gross_salary(0) is None


def test_calculate_gross_salary_negative_basic_salary():
    assert calculate_gross_salary(-5000) is None


def test_calculate_gross_salary_zero_allowances():
    # basic_salary = 10000
    # house (0%) = 0
    # medical (0%) = 0
    # transport = 0
    # total = 10000
    assert calculate_gross_salary(10000, house_allowance_pct=0, medical_allowance_pct=0, transport_allowance=0) == 10000.0
