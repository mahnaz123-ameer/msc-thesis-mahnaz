import pytest
from staff import add_staff

def test_add_staff_success():
    staff = {}
    success, message = add_staff(staff, "S001", "Alice Smith", "Professor", 5000.0, "Computer Science")
    
    assert success is True
    assert message == "Staff added"
    assert "S001" in staff
    assert staff["S001"] == {
        "name": "Alice Smith",
        "role": "Professor",
        "basic_salary": 5000.0,
        "department": "Computer Science",
        "active": True,
    }

def test_add_staff_duplicate_id():
    staff = {
        "S001": {
            "name": "Alice Smith",
            "role": "Professor",
            "basic_salary": 5000.0,
            "department": "Computer Science",
            "active": True,
        }
    }
    success, message = add_staff(staff, "S001", "Bob Jones", "Lecturer", 4000.0, "Mathematics")
    
    assert success is False
    assert message == "Staff ID already exists"
    # Ensure existing staff wasn't overwritten
    assert staff["S001"]["name"] == "Alice Smith"
    assert len(staff) == 1

def test_add_staff_zero_salary():
    staff = {}
    success, message = add_staff(staff, "S002", "Charlie Brown", "Administrator", 0, "Administration")
    
    assert success is False
    assert message == "Salary must be positive"
    assert "S002" not in staff
    assert len(staff) == 0

def test_add_staff_negative_salary():
    staff = {}
    success, message = add_staff(staff, "S003", "Diana Prince", "Researcher", -1500.50, "Physics")
    
    assert success is False
    assert message == "Salary must be positive"
    assert "S003" not in staff
    assert len(staff) == 0

def test_add_staff_edge_case_minimal_positive_salary():
    staff = {}
    # Smallest positive float/int representation
    success, message = add_staff(staff, "S004", "Eve Davis", "Assistant", 0.01, "Library")
    
    assert success is True
    assert message == "Staff added"
    assert staff["S004"]["basic_salary"] == 0.01
