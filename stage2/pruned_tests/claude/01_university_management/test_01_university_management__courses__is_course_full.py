import pytest
from courses import is_course_full


@pytest.fixture
def courses():
    return {
        "CS101": {"enrolled": ["S1", "S2"], "max_students": 30},
        "MA101": {"enrolled": ["S1", "S2", "S3"], "max_students": 3},
        "PH101": {"enrolled": ["S1", "S2", "S3", "S4"], "max_students": 3},
        "EN101": {"enrolled": [], "max_students": 25},
    }


def test_not_full_course(courses):
    assert is_course_full(courses, "CS101") is False


def test_exactly_full_course(courses):
    assert is_course_full(courses, "MA101") is True


def test_over_capacity_course_is_full(courses):
    assert is_course_full(courses, "PH101") is True


def test_empty_course_not_full(courses):
    assert is_course_full(courses, "EN101") is False


def test_one_below_capacity_not_full():
    courses = {"C": {"enrolled": ["S1"], "max_students": 2}}
    assert is_course_full(courses, "C") is False


def test_zero_capacity_course_is_full():
    courses = {"C": {"enrolled": [], "max_students": 0}}
    assert is_course_full(courses, "C") is True


def test_unknown_course_returns_false(courses):
    assert is_course_full(courses, "XX999") is False


def test_empty_courses_returns_false():
    assert is_course_full({}, "CS101") is False


def test_missing_max_students_raises():
    with pytest.raises(KeyError):
        is_course_full({"C": {"enrolled": []}}, "C")


def test_none_courses_raises():
    with pytest.raises(TypeError):
        is_course_full(None, "CS101")
