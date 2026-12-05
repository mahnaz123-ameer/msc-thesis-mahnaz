import pytest
from courses import count_enrolled


@pytest.fixture
def courses():
    return {
        "CS101": {"credits": 3, "enrolled": ["S1", "S2", "S3"], "max_students": 30},
        "MA101": {"credits": 4, "enrolled": ["S1"], "max_students": 30},
        "EN101": {"credits": 3, "enrolled": [], "max_students": 30},
    }


def test_count_multiple_enrolled(courses):
    assert count_enrolled(courses, "CS101") == 3


def test_count_single_enrolled(courses):
    assert count_enrolled(courses, "MA101") == 1


def test_count_empty_course(courses):
    assert count_enrolled(courses, "EN101") == 0


def test_unknown_course_returns_zero(courses):
    assert count_enrolled(courses, "XX999") == 0


def test_empty_courses_dict_returns_zero():
    assert count_enrolled({}, "CS101") == 0


def test_course_id_is_case_sensitive(courses):
    assert count_enrolled(courses, "cs101") == 0


def test_none_course_id_returns_zero(courses):
    assert count_enrolled(courses, None) == 0


def test_does_not_modify_courses(courses):
    count_enrolled(courses, "CS101")
    assert courses["CS101"]["enrolled"] == ["S1", "S2", "S3"]


def test_missing_enrolled_key_raises():
    with pytest.raises(KeyError):
        count_enrolled({"CS101": {"credits": 3}}, "CS101")


def test_none_courses_raises():
    with pytest.raises(TypeError):
        count_enrolled(None, "CS101")
