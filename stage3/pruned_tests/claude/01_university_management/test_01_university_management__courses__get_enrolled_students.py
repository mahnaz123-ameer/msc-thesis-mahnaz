import pytest
from courses import get_enrolled_students


@pytest.fixture
def courses():
    return {
        "CS101": {"credits": 3, "enrolled": ["S1", "S2", "S3"], "max_students": 30},
        "MA101": {"credits": 4, "enrolled": ["S4"], "max_students": 30},
        "EN101": {"credits": 3, "enrolled": [], "max_students": 30},
    }


def test_returns_enrolled_list(courses):
    assert get_enrolled_students(courses, "CS101") == ["S1", "S2", "S3"]


def test_returns_single_student(courses):
    assert get_enrolled_students(courses, "MA101") == ["S4"]


def test_empty_course_returns_empty_list(courses):
    assert get_enrolled_students(courses, "EN101") == []


def test_preserves_order(courses):
    assert get_enrolled_students(courses, "CS101")[0] == "S1"
    assert get_enrolled_students(courses, "CS101")[-1] == "S3"


def test_returns_same_list_object(courses):
    assert get_enrolled_students(courses, "CS101") is courses["CS101"]["enrolled"]


def test_unknown_course_returns_empty_list(courses):
    assert get_enrolled_students(courses, "XX999") == []


def test_empty_courses_returns_empty_list():
    assert get_enrolled_students({}, "CS101") == []


def test_none_course_id_returns_empty_list(courses):
    assert get_enrolled_students(courses, None) == []


def test_missing_enrolled_key_raises():
    with pytest.raises(KeyError):
        get_enrolled_students({"CS101": {"credits": 3}}, "CS101")


def test_none_courses_raises():
    with pytest.raises(TypeError):
        get_enrolled_students(None, "CS101")
