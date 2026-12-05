import pytest
from student import transfer_student_program


@pytest.fixture
def students():
    return {
        "S1": {"name": "Alice", "program": "Physics"},
        "S2": {"name": "Bob", "program": "Mathematics"},
    }


def test_transfer_success(students):
    assert transfer_student_program(students, "S1", "Computer Science") == (True, "Program transferred")
    assert students["S1"]["program"] == "Computer Science"


def test_transfer_strips_whitespace(students):
    transfer_student_program(students, "S1", "  Chemistry  ")
    assert students["S1"]["program"] == "Chemistry"


def test_transfer_to_same_program(students):
    assert transfer_student_program(students, "S1", "Physics") == (True, "Program transferred")
    assert students["S1"]["program"] == "Physics"


def test_transfer_does_not_affect_others(students):
    transfer_student_program(students, "S1", "Biology")
    assert students["S2"]["program"] == "Mathematics"


def test_transfer_adds_program_if_missing():
    s = {"S1": {"name": "X"}}
    assert transfer_student_program(s, "S1", "Art") == (True, "Program transferred")
    assert s["S1"]["program"] == "Art"


def test_transfer_unknown_student(students):
    assert transfer_student_program(students, "S9", "Biology") == (False, "Student not found")


def test_transfer_empty_program(students):
    assert transfer_student_program(students, "S1", "") == (False, "Program name cannot be empty")
    assert students["S1"]["program"] == "Physics"


def test_transfer_whitespace_only_program(students):
    assert transfer_student_program(students, "S1", "   \t\n") == (False, "Program name cannot be empty")


def test_unknown_student_checked_before_program(students):
    assert transfer_student_program(students, "S9", "") == (False, "Student not found")


def test_transfer_none_program_raises(students):
    with pytest.raises(AttributeError):
        transfer_student_program(students, "S1", None)


def test_transfer_none_students_raises():
    with pytest.raises(TypeError):
        transfer_student_program(None, "S1", "Art")
