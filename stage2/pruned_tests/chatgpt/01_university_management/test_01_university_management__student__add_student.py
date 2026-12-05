import pytest

from student import add_student


def test_add_student_successfully():
    students = {}

    result = add_student(
        students, 101, "John Doe", 22,
        "john@example.com", "CSE", 3
    )

    assert result == (True, "Student added successfully")
    assert 101 in students
    assert students[101] == {
        "name": "John Doe",
        "age": 22,
        "email": "john@example.com",
        "program": "CSE",
        "year": 3,
        "active": True,
        "cgpa": 0.0,
    }


def test_add_student_with_existing_id():
    students = {
        101: {
            "name": "John Doe",
            "age": 22,
            "email": "john@example.com",
            "program": "CSE",
            "year": 3,
            "active": True,
            "cgpa": 3.5,
        }
    }

    result = add_student(
        students, 101, "Jane Doe", 21,
        "jane@example.com", "CSE", 2
    )

    assert result == (False, "Student ID already exists")
    assert students[101]["name"] == "John Doe"


def test_add_student_with_empty_name():
    students = {}

    result = add_student(
        students, 102, "", 22,
        "john@example.com", "CSE", 3
    )

    assert result == (False, "Name cannot be empty")
    assert 102 not in students


def test_add_student_with_whitespace_name():
    students = {}

    result = add_student(
        students, 102, "   ", 22,
        "john@example.com", "CSE", 3
    )

    assert result == (False, "Name cannot be empty")


def test_add_student_trims_name_whitespace():
    students = {}

    result = add_student(
        students, 103, "  Jane Doe  ", 21,
        "jane@example.com", "CSE", 2
    )

    assert result == (True, "Student added successfully")
    assert students[103]["name"] == "Jane Doe"


def test_add_student_with_minimum_age():
    students = {}

    result = add_student(
        students, 104, "John Doe", 16,
        "john@example.com", "CSE", 1
    )

    assert result == (True, "Student added successfully")


def test_add_student_with_maximum_age():
    students = {}

    result = add_student(
        students, 105, "John Doe", 60,
        "john@example.com", "CSE", 6
    )

    assert result == (True, "Student added successfully")


@pytest.mark.parametrize("age", [15, 10, 0, -1, 61, 70, 100])
def test_add_student_with_invalid_age(age):
    students = {}

    result = add_student(
        students, 106, "John Doe", age,
        "john@example.com", "CSE", 3
    )

    assert result == (False, "Age must be between 16 and 60")
    assert 106 not in students


def test_add_student_with_invalid_email_without_at():
    students = {}

    result = add_student(
        students, 107, "John Doe", 22,
        "johnexample.com", "CSE", 3
    )

    assert result == (False, "Invalid email address")


def test_add_student_with_invalid_email_without_dot():
    students = {}

    result = add_student(
        students, 108, "John Doe", 22,
        "john@examplecom", "CSE", 3
    )

    assert result == (False, "Invalid email address")


def test_add_student_with_empty_email():
    students = {}

    result = add_student(
        students, 109, "John Doe", 22,
        "", "CSE", 3
    )

    assert result == (False, "Invalid email address")


def test_add_student_converts_email_to_lowercase():
    students = {}

    result = add_student(
        students, 110, "John Doe", 22,
        "JOHN@EXAMPLE.COM", "CSE", 3
    )

    assert result == (True, "Student added successfully")
    assert students[110]["email"] == "john@example.com"


def test_add_student_with_minimum_year():
    students = {}

    result = add_student(
        students, 111, "John Doe", 22,
        "john@example.com", "CSE", 1
    )

    assert result == (True, "Student added successfully")


def test_add_student_with_maximum_year():
    students = {}

    result = add_student(
        students, 112, "John Doe", 22,
        "john@example.com", "CSE", 6
    )

    assert result == (True, "Student added successfully")


@pytest.mark.parametrize("year", [0, -1, 7, 8, 10])
def test_add_student_with_invalid_year(year):
    students = {}

    result = add_student(
        students, 113, "John Doe", 22,
        "john@example.com", "CSE", year
    )

    assert result == (False, "Year must be between 1 and 6")
    assert 113 not in students


def test_add_student_initializes_default_values():
    students = {}

    add_student(
        students, 114, "John Doe", 22,
        "john@example.com", "CSE", 3
    )

    assert students[114]["active"] is True
    assert students[114]["cgpa"] == 0.0


def test_add_multiple_students():
    students = {}

    result1 = add_student(
        students, 115, "John Doe", 22,
        "john@example.com", "CSE", 3
    )

    result2 = add_student(
        students, 116, "Jane Doe", 21,
        "jane@example.com", "EEE", 2
    )

    assert result1 == (True, "Student added successfully")
    assert result2 == (True, "Student added successfully")
    assert len(students) == 2


def test_add_student_with_numeric_student_id():
    students = {}

    result = add_student(
        students, 0, "John Doe", 22,
        "john@example.com", "CSE", 3
    )

    assert result == (True, "Student added successfully")
    assert 0 in students


def test_add_student_with_string_student_id():
    students = {}

    result = add_student(
        students, "DU101", "John Doe", 22,
        "john@example.com", "CSE", 3
    )

    assert result == (True, "Student added successfully")
    assert "DU101" in students


def test_add_student_preserves_existing_students():
    students = {
        100: {
            "name": "Existing Student",
            "age": 23,
            "email": "existing@example.com",
            "program": "EEE",
            "year": 4,
            "active": True,
            "cgpa": 3.8,
        }
    }

    result = add_student(
        students, 117, "New Student", 21,
        "new@example.com", "CSE", 2
    )

    assert result == (True, "Student added successfully")
    assert len(students) == 2
    assert students[100]["name"] == "Existing Student"


@pytest.mark.parametrize(
    "name",
    [None, "", " ", "\t", "\n"]
)
def test_add_student_with_invalid_name_values(name):
    students = {}

    if name is None:
        with pytest.raises(AttributeError):
            add_student(
                students, 118, name, 22,
                "john@example.com", "CSE", 3
            )
    else:
        result = add_student(
            students, 118, name, 22,
            "john@example.com", "CSE", 3
        )
        assert result == (False, "Name cannot be empty")


def test_add_student_with_invalid_email_format():
    students = {}

    result = add_student(
        students, 119, "John Doe", 22,
        "john@.com", "CSE", 3
    )

    # The function only checks for '@' and '.'
    assert result == (True, "Student added successfully")


def test_add_student_with_empty_program():
    students = {}

    result = add_student(
        students, 120, "John Doe", 22,
        "john@example.com", "", 3
    )

    assert result == (True, "Student added successfully")
    assert students[120]["program"] == ""
