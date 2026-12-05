import pytest
from student import update_student_year


@pytest.fixture
def students():
    return {"S1": {"name": "Alice", "year": 1}, "S2": {"name": "Bob", "year": 3}}


def test_update_valid_year(students):
    assert update_student_year(students, "S1", 2) == (True, "Year updated")
    assert students["S1"]["year"] == 2


@pytest.mark.parametrize("year", [1, 6])
def test_boundary_years_accepted(students, year):
    assert update_student_year(students, "S1", year) == (True, "Year updated")
    assert students["S1"]["year"] == year


@pytest.mark.parametrize("year", [0, 7, -1, 100])
def test_out_of_range_rejected(students, year):
    assert update_student_year(students, "S1", year) == (False, "Invalid year")
    assert students["S1"]["year"] == 1


def test_other_students_unchanged(students):
    update_student_year(students, "S1", 4)
    assert students["S2"]["year"] == 3


def test_unknown_student(students):
    assert update_student_year(students, "S9", 2) == (False, "Student not found")


def test_unknown_student_checked_before_year(students):
    assert update_student_year(students, "S9", 99) == (False, "Student not found")


def test_float_year_in_range_is_stored_as_is(students):
    assert update_student_year(students, "S1", 2.5) == (True, "Year updated")
    assert students["S1"]["year"] == 2.5


def test_none_year_raises(students):
    with pytest.raises(TypeError):
        update_student_year(students, "S1", None)


def test_string_year_raises(students):
    with pytest.raises(TypeError):
        update_student_year(students, "S1", "2")
