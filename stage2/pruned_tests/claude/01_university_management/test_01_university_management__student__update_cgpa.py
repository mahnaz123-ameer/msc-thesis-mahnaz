import pytest
from student import update_cgpa


@pytest.fixture
def students():
    return {"S1": {"name": "Alice", "cgpa": 3.0}, "S2": {"name": "Bob", "cgpa": 2.5}}


def test_update_valid_cgpa(students):
    assert update_cgpa(students, "S1", 3.5) == (True, "CGPA updated")
    assert students["S1"]["cgpa"] == 3.5


def test_cgpa_rounded_to_two_decimals(students):
    update_cgpa(students, "S1", 3.14159)
    assert students["S1"]["cgpa"] == 3.14


def test_lower_bound_zero(students):
    assert update_cgpa(students, "S1", 0.0) == (True, "CGPA updated")
    assert students["S1"]["cgpa"] == 0.0


def test_upper_bound_four(students):
    assert update_cgpa(students, "S1", 4.0) == (True, "CGPA updated")
    assert students["S1"]["cgpa"] == 4.0


def test_integer_cgpa(students):
    assert update_cgpa(students, "S1", 3) == (True, "CGPA updated")
    assert students["S1"]["cgpa"] == 3


def test_does_not_affect_other_students(students):
    update_cgpa(students, "S1", 3.9)
    assert students["S2"]["cgpa"] == 2.5


def test_below_zero_rejected(students):
    assert update_cgpa(students, "S1", -0.01) == (False, "CGPA must be between 0.0 and 4.0")
    assert students["S1"]["cgpa"] == 3.0


def test_above_four_rejected(students):
    assert update_cgpa(students, "S1", 4.01) == (False, "CGPA must be between 0.0 and 4.0")
    assert students["S1"]["cgpa"] == 3.0


def test_unknown_student(students):
    assert update_cgpa(students, "S9", 3.0) == (False, "Student not found")


def test_unknown_student_checked_before_range(students):
    assert update_cgpa(students, "S9", 10) == (False, "Student not found")


def test_none_cgpa_raises(students):
    with pytest.raises(TypeError):
        update_cgpa(students, "S1", None)


def test_string_cgpa_raises(students):
    with pytest.raises(TypeError):
        update_cgpa(students, "S1", "3.5")
