import pytest
from staff import remove_staff


def test_remove_staff_success():
    """Test successfully removing an existing staff member."""
    staff = {
        "S001": {"name": "Alice", "role": "Professor"},
        "S002": {"name": "Bob", "role": "Administrator"},
    }
    success, message = remove_staff(staff, "S001")
    
    assert success is True
    assert message == "Staff removed"
    assert "S001" not in staff
    assert "S002" in staff
    assert len(staff) == 1


def test_remove_staff_not_found():
    """Test attempting to remove a staff member ID that does not exist."""
    staff = {
        "S001": {"name": "Alice", "role": "Professor"}
    }
    success, message = remove_staff(staff, "S999")
    
    assert success is False
    assert message == "Staff not found"
    assert "S001" in staff
    assert len(staff) == 1


def test_remove_staff_empty_dictionary():
    """Test attempting to remove a staff member from an empty dictionary."""
    staff = {}
    success, message = remove_staff(staff, "S001")
    
    assert success is False
    assert message == "Staff not found"
    assert staff == {}


def test_remove_staff_different_key_types():
    """Test removal when dictionary keys are integers instead of strings."""
    staff = {
        101: {"name": "Charlie", "role": "Technician"}
    }
    success, message = remove_staff(staff, 101)
    
    assert success is True
    assert message == "Staff removed"
    assert 101 not in staff
    assert len(staff) == 0
