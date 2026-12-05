import pytest
from staff import add_staff


def test_add_new_staff_success():
    staff = {}
    ok, msg = add_staff(staff, "S1", "Alice", "Lecturer", 50000, "CS")
    assert ok is True
    assert msg == "Staff added"
    assert staff["S1"] == {
        "name": "Alice",
        "role": "Lecturer",
        "basic_salary": 50000,
        "department": "CS",
        "active": True,
    }


def test_new_staff_is_active():
    staff = {}
    add_staff(staff, "S1", "Bob", "Clerk", 20000, "Admin")
    assert staff["S1"]["active"] is True


def test_add_multiple_staff():
    staff = {}
    add_staff(staff, "S1", "A", "R", 100, "D")
    add_staff(staff, "S2", "B", "R", 200, "D")
    assert set(staff) == {"S1", "S2"}


def test_duplicate_id_rejected():
    staff = {}
    add_staff(staff, "S1", "Alice", "Lecturer", 50000, "CS")
    ok, msg = add_staff(staff, "S1", "Other", "Clerk", 10000, "Admin")
    assert ok is False
    assert msg == "Staff ID already exists"
    assert staff["S1"]["name"] == "Alice"


def test_duplicate_checked_before_salary():
    staff = {"S1": {"name": "X"}}
    ok, msg = add_staff(staff, "S1", "Y", "R", -5, "D")
    assert (ok, msg) == (False, "Staff ID already exists")


def test_zero_salary_rejected():
    staff = {}
    ok, msg = add_staff(staff, "S1", "A", "R", 0, "D")
    assert (ok, msg) == (False, "Salary must be positive")
    assert staff == {}


def test_negative_salary_rejected():
    staff = {}
    ok, msg = add_staff(staff, "S1", "A", "R", -100, "D")
    assert ok is False
    assert msg == "Salary must be positive"
    assert "S1" not in staff


def test_small_positive_float_salary_accepted():
    staff = {}
    ok, _ = add_staff(staff, "S1", "A", "R", 0.01, "D")
    assert ok is True
    assert staff["S1"]["basic_salary"] == 0.01


def test_integer_staff_id():
    staff = {}
    ok, _ = add_staff(staff, 101, "A", "R", 1000, "D")
    assert ok is True
    assert 101 in staff


def test_empty_name_allowed():
    staff = {}
    ok, _ = add_staff(staff, "S1", "", "R", 1000, "D")
    assert ok is True
    assert staff["S1"]["name"] == ""


def test_none_salary_raises():
    with pytest.raises(TypeError):
        add_staff({}, "S1", "A", "R", None, "D")


def test_string_salary_raises():
    with pytest.raises(TypeError):
        add_staff({}, "S1", "A", "R", "5000", "D")


def test_none_staff_dict_raises():
    with pytest.raises(TypeError):
        add_staff(None, "S1", "A", "R", 1000, "D")
