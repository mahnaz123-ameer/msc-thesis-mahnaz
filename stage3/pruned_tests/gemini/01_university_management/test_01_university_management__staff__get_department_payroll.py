import pytest
from unittest.mock import patch
from staff import get_department_payroll

# Mock calculate_gross_salary since it is called within get_department_payroll
@pytest.fixture(autouse=True)
def mock_calculate_gross_salary():
    with patch("staff.calculate_gross_salary") as mock_calc:
        # Define a simple mock behavior: return the basic salary as gross salary, 
        # or return 0 if basic_salary is negative/invalid, etc.
        def side_effect(basic_salary):
            if basic_salary < 0:
                return 0
            return basic_salary
        mock_calc.side_effect = side_effect
        yield mock_calc

def test_get_department_payroll_normal():
    staff_data = {
        "emp1": {"department": "HR", "active": True, "basic_salary": 3000.0},
        "emp2": {"department": "HR", "active": True, "basic_salary": 2500.0},
        "emp3": {"department": "Engineering", "active": True, "basic_salary": 5000.0},
    }
    
    payroll = get_department_payroll(staff_data, "HR")
    assert payroll == 5500.0

def test_get_department_payroll_inactive_staff():
    staff_data = {
        "emp1": {"department": "HR", "active": True, "basic_salary": 3000.0},
        "emp2": {"department": "HR", "active": False, "basic_salary": 4000.0},
    }
    
    payroll = get_department_payroll(staff_data, "HR")
    assert payroll == 3000.0

def test_get_department_payroll_department_mismatch():
    staff_data = {
        "emp1": {"department": "Finance", "active": True, "basic_salary": 3000.0},
    }
    
    payroll = get_department_payroll(staff_data, "HR")
    assert payroll == 0.0

def test_get_department_payroll_empty_staff():
    staff_data = {}
    
    payroll = get_department_payroll(staff_data, "HR")
    assert payroll == 0.0

def test_get_department_payroll_rounding():
    staff_data = {
        "emp1": {"department": "HR", "active": True, "basic_salary": 1000.123},
        "emp2": {"department": "HR", "active": True, "basic_salary": 2000.456},
    }
    
    payroll = get_department_payroll(staff_data, "HR")
    # 1000.123 + 2000.456 = 3000.579 -> rounds to 3000.58
    assert payroll == 3000.58

def test_get_department_payroll_zero_gross_salary(mock_calculate_gross_salary):
    mock_calculate_gross_salary.side_effect = lambda salary: 0
    
    staff_data = {
        "emp1": {"department": "HR", "active": True, "basic_salary": 3000.0},
    }
    
    payroll = get_department_payroll(staff_data, "HR")
    assert payroll == 0.0

def test_get_department_payroll_missing_department_key():
    staff_data = {
        "emp1": {"active": True, "basic_salary": 3000.0},
    }
    
    with pytest.raises(KeyError):
        get_department_payroll(staff_data, "HR")

def test_get_department_payroll_missing_active_key():
    staff_data = {
        "emp1": {"department": "HR", "basic_salary": 3000.0},
    }
    
    with pytest.raises(KeyError):
        get_department_payroll(staff_data, "HR")
