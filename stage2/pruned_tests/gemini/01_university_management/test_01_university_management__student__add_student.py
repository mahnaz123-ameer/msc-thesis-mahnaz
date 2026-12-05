import pytest

from student import add_student


def test_add_student_success_normalizes_fields():
    students = {}

    ok, msg = add_student(
        students,
        "STU-101",
        "  Amina Rahman  ",
        20,
        "Amina.Rahman@Example.EDU",
        "Computer Science",
        2,
    )

    assert ok is True
    assert msg == "Student added successfully"
    assert students["STU-101"] == {
        "name": "Amina Rahman",
        "age": 20,
        "email": "amina.rahman@example.edu",
        "program": "Computer Science",
        "year": 2,
        "active": True,
        "cgpa": 0.0,
    }


def test_add_student_boundary_ages_and_years():
    students = {}

    ok_min, _ = add_student(students, "S-MIN", "Min Student", 16, "min@uni.edu", "Math", 1)
    ok_max, _ = add_student(students, "S-MAX", "Max Student", 60, "max@uni.edu", "Physics", 6)

    assert ok_min is True
    assert ok_max is True
    assert students["S-MIN"]["age"] == 16
    assert students["S-MIN"]["year"] == 1
    assert students["S-MAX"]["age"] == 60
    assert students["S-MAX"]["year"] == 6


def test_duplicate_student_id_rejected():
    students = {
        "S-1": {
            "name": "Existing",
            "age": 19,
            "email": "existing@uni.edu",
            "program": "EE",
            "year": 1,
            "active": True,
            "cgpa": 3.5,
        }
    }

    ok, msg = add_student(students, "S-1", "New Name", 21, "new@uni.edu", "CS", 2)

    assert ok is False
    assert msg == "Student ID already exists"
    assert students["S-1"]["name"] == "Existing"


def test_empty_or_whitespace_name_rejected():
    students = {}

    ok_empty, msg_empty = add_student(students, "S-1", "", 18, "a@b.com", "CS", 1)
    ok_spaces, msg_spaces = add_student(students, "S-2", "   \t\n  ", 18, "a@b.com", "CS", 1)

    assert ok_empty is False
    assert msg_empty == "Name cannot be empty"
    assert ok_spaces is False
    assert msg_spaces == "Name cannot be empty"
    assert students == {}


def test_invalid_age_rejected():
    students = {}

    ok_young, msg_young = add_student(students, "S-1", "Young", 15, "a@b.com", "CS", 1)
    ok_old, msg_old = add_student(students, "S-2", "Old", 61, "a@b.com", "CS", 1)

    assert ok_young is False
    assert msg_young == "Age must be between 16 and 60"
    assert ok_old is False
    assert msg_old == "Age must be between 16 and 60"
    assert students == {}


def test_invalid_email_rejected():
    students = {}

    ok_no_at, msg_no_at = add_student(students, "S-1", "Alex", 19, "alex.example.com", "CS", 1)
    ok_no_dot, msg_no_dot = add_student(students, "S-2", "Alex", 19, "alex@localhost", "CS", 1)

    assert ok_no_at is False
    assert msg_no_at == "Invalid email address"
    assert ok_no_dot is False
    assert msg_no_dot == "Invalid email address"
    assert students == {}


def test_invalid_year_rejected():
    students = {}

    ok_low, msg_low = add_student(students, "S-1", "Alex", 19, "a@b.com", "CS", 0)
    ok_high, msg_high = add_student(students, "S-2", "Alex", 19, "a@b.com", "CS", 7)

    assert ok_low is False
    assert msg_low == "Year must be between 1 and 6"
    assert ok_high is False
    assert msg_high == "Year must be between 1 and 6"
    assert students == {}


def test_invalid_types_raise_expected_exceptions():
    students = {}

    with pytest.raises(AttributeError):
        add_student(students, "S-1", None, 20, "a@b.com", "CS", 1)  # type: ignore[arg-type]

    with pytest.raises(TypeError):
        add_student(students, "S-2", "Alex", "20", "a@b.com", "CS", 1)  # type: ignore[arg-type]

    with pytest.raises(TypeError):
        add_student(students, ["unhashable"], "Alex", 20, "a@b.com", "CS", 1)  # type: ignore[arg-type]
