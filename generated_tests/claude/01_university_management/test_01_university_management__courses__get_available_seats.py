import pytest
from courses import get_available_seats


@pytest.fixture
def courses():
    return {
        "CS101": {"credits": 3, "enrolled": ["S1", "S2"], "max_students": 30},
        "MA101": {"credits": 4, "enrolled": ["S1", "S2", "S3"], "max_students": 3},
        "EN101": {"credits": 3, "enrolled": [], "max_students": 25},
    }


def test_partially_filled_course(courses):
    assert get_available_seats(courses, "CS101") == 28


def test_full_course_has_zero_seats(courses):
    assert get_available_seats(courses, "MA101") == 0


def test_empty_course_has_all_seats(courses):
    assert get_available_seats(courses, "EN101") == 25


def test_over_enrolled_course_returns_negative():
    courses = {"CS101": {"enrolled": ["S1", "S2", "S3"], "max_students": 2}}
    assert get_available_seats(courses, "CS101") == -1


def test_zero_capacity_course():
    courses = {"CS101": {"enrolled": [], "max_students": 0}}
    assert get_available_seats(courses, "CS101") == 0


def test_unknown_course_returns_zero(courses):
    assert get_available_seats(courses, "XX999") == 0


def test_empty_courses_returns_zero():
    assert get_available_seats({}, "CS101") == 0


def test_none_course_id_returns_zero(courses):
    assert get_available_seats(courses, None) == 0


def test_missing_max_students_raises():
    with pytest.raises(KeyError):
        get_available_seats({"CS101": {"enrolled": []}}, "CS101")


def test_missing_enrolled_raises():
    with pytest.raises(KeyError):
        get_available_seats({"CS101": {"max_students": 10}}, "CS101")


def test_none_courses_raises():
    with pytest.raises(TypeError):
        get_available_seats(None, "CS101")
