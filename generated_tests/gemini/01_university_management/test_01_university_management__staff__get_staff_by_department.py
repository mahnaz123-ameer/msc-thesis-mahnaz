import pytest
from staff import get_staff_by_department


def test_get_staff_by_department_normal():
    staff = {
        "1": {"name": "Alice", "department": "HR", "active": True},
        "2": {"name": "Bob", "department": "IT", "active": True},
        "3": {"name": "Charlie", "department": "HR", "active": False},
    }
    result = get_staff_by_department(staff, "HR")
    assert result == {
        "1": {"name": "Alice", "department": "HR", "active": True}
    }


def test_get_staff_by_department_multiple_matches():
    staff = {
        "1": {"name": "Alice", "department": "IT", "active": True},
        "2": {"name": "Bob", "department": "IT", "active": True},
        "3": {"name": "Charlie", "department": "IT", "active": False},
    }
    result = get_staff_by_department(staff, "IT")
    assert result == {
        "1": {"name": "Alice", "department": "IT", "active": True},
        "2": {"name": "Bob", "department": "IT", "active": True},
    }


def test_get_staff_by_department_no_active_staff():
    staff = {
        "1": {"name": "Alice", "department": "Finance", "active": False},
        "2": {"name": "Bob", "department": "Finance", "active": False},
    }
    result = get_staff_by_department(staff, "Finance")
    assert result == {}


def test_get_staff_by_department_department_not_found():
    staff = {
        "1": {"name": "Alice", "department": "HR", "active": True},
    }
    result = get_staff_by_department(staff, "Engineering")
    assert result == {}


def test_get_staff_by_department_empty_staff_dict():
    staff = {}
    result = get_staff_by_department(staff, "HR")
    assert result == {}


def test_get_staff_by_department_invalid_missing_keys():
    # If the dictionary values lack required keys, it should raise KeyError
    staff = {
        "1": {"name": "Alice"}  # Missing 'department' and 'active'
    }
    with pytest.raises(KeyError):
        get_staff_by_department(staff, "HR")
