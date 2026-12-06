import pytest
from staff import remove_staff


@pytest.fixture
def staff():
    return {
        "T1": {"name": "Dr. Khan", "department": "CS", "workload": 12},
        "T2": {"name": "Dr. Ali", "department": "Math", "workload": 9},
    }


def test_remove_existing_staff(staff):
    assert remove_staff(staff, "T1") == (True, "Staff removed")
    assert "T1" not in staff


def test_remove_leaves_others(staff):
    remove_staff(staff, "T1")
    assert "T2" in staff
    assert len(staff) == 1


def test_remove_last_staff_leaves_empty():
    staff = {"T1": {"name": "X"}}
    remove_staff(staff, "T1")
    assert staff == {}


def test_remove_twice_second_fails(staff):
    remove_staff(staff, "T1")
    assert remove_staff(staff, "T1") == (False, "Staff not found")


def test_remove_unknown_staff(staff):
    assert remove_staff(staff, "T99") == (False, "Staff not found")
    assert len(staff) == 2


def test_remove_from_empty_dict():
    assert remove_staff({}, "T1") == (False, "Staff not found")


def test_case_sensitive_id(staff):
    assert remove_staff(staff, "t1") == (False, "Staff not found")


def test_none_staff_id(staff):
    assert remove_staff(staff, None) == (False, "Staff not found")


def test_none_staff_raises():
    with pytest.raises(TypeError):
        remove_staff(None, "T1")
