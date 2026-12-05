import pytest
from student import update_student_email


@pytest.fixture
def students():
    return {"S1": {"name": "Alice", "email": "alice@uni.edu"}, "S2": {"name": "Bob", "email": "bob@uni.edu"}}


def test_update_valid_email(students):
    assert update_student_email(students, "S1", "alice.new@uni.edu") == (True, "Email updated")
    assert students["S1"]["email"] == "alice.new@uni.edu"


def test_email_is_lowercased(students):
    update_student_email(students, "S1", "Alice@UNI.EDU")
    assert students["S1"]["email"] == "alice@uni.edu"


def test_other_students_unchanged(students):
    update_student_email(students, "S1", "a@b.c")
    assert students["S2"]["email"] == "bob@uni.edu"


def test_minimal_email_with_at_and_dot(students):
    assert update_student_email(students, "S1", "@.") == (True, "Email updated")


def test_missing_at_rejected(students):
    assert update_student_email(students, "S1", "alice.uni.edu") == (False, "Invalid email address")
    assert students["S1"]["email"] == "alice@uni.edu"


def test_missing_dot_rejected(students):
    assert update_student_email(students, "S1", "alice@uniedu") == (False, "Invalid email address")


def test_empty_email_rejected(students):
    assert update_student_email(students, "S1", "") == (False, "Invalid email address")


def test_unknown_student(students):
    assert update_student_email(students, "S9", "x@y.com") == (False, "Student not found")


def test_unknown_student_checked_before_email(students):
    assert update_student_email(students, "S9", "bad") == (False, "Student not found")


def test_none_email_raises(students):
    with pytest.raises(TypeError):
        update_student_email(students, "S1", None)
