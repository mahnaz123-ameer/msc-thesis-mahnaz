import pytest
from staff import calculate_net_salary

def test_calculate_net_salary_normal():
    # Standard calculation with all parameters
    assert calculate_net_salary(5000.0, 500.0, 300.0, 200.0) == 4000.0

def test_calculate_net_salary_default_other_deductions():
    # Calculation using the default value for other_deductions
    assert calculate_net_salary(5000.0, 500.0, 300.0) == 4200.0

def test_calculate_net_salary_zero_values():
    # Gross salary and deductions are zero
    assert calculate_net_salary(0.0, 0.0, 0.0, 0.0) == 0.0

def test_calculate_net_salary_floating_point_rounding():
    # Ensuring rounding to 2 decimal places works correctly
    assert calculate_net_salary(1000.0, 333.33, 111.11, 0.0) == 555.56

def test_calculate_net_salary_negative_gross():
    # Negative gross salary should return None
    assert calculate_net_salary(-100.0, 50.0, 50.0) is None

def test_calculate_net_salary_negative_tax():
    # Negative tax should return None
    assert calculate_net_salary(5000.0, -10.0, 100.0) is None

def test_calculate_net_salary_negative_provident_fund():
    # Negative provident fund should return None
    assert calculate_net_salary(5000.0, 500.0, -50.0) is None

def test_calculate_net_salary_negative_other_deductions():
    # Negative other deductions should return None
    assert calculate_net_salary(5000.0, 500.0, 300.0, -20.0) is None
