import pytest
from courses import get_course_credits


@pytest.fixture
def courses():
    return {
        "CS101": {"credits": 3, "enrolled": []},
        "MA101": {"credits": 4, "enrolled": []},
        "SEM1": {"credits": 0, "enrolled": []},
        "LAB1": {"credits": 1.5, "enrolled": []},
    }


def test_returns_credits_for_existing_course(courses):
    assert get_course_credits(courses, "CS101") == 3


def test_returns_credits_for_another_course(courses):
    assert get_course_credits(courses, "MA101") == 4


def test_zero_credit_course_returns_zero_not_none(courses):
    result = get_course_credits(courses, "SEM1")
    assert result == 0
    assert result is not None


def test_fractional_credits(courses):
    assert get_course_credits(courses, "LAB1") == 1.5


def test_unknown_course_returns_none(courses):
    assert get_course_credits(courses, "XX999") is None


def test_empty_courses_returns_none():
    assert get_course_credits({}, "CS101") is None


def test_case_sensitive_course_id(courses):
    assert get_course_credits(courses, "cs101") is None


def test_none_course_id_returns_none(courses):
    assert get_course_credits(courses, None) is None


def test_missing_credits_key_raises():
    with pytest.raises(KeyError):
        get_course_credits({"CS101": {"enrolled": []}}, "CS101")


def test_none_courses_raises():
    with pytest.raises(TypeError):
        get_course_credits(None, "CS101")
