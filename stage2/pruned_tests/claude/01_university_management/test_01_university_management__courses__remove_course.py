import pytest
from courses import remove_course


@pytest.fixture
def courses():
    return {
        "CS101": {"credits": 3, "enrolled": ["S1"]},
        "MA101": {"credits": 4, "enrolled": []},
    }


def test_remove_existing_course(courses):
    assert remove_course(courses, "CS101") == (True, "Course removed")
    assert "CS101" not in courses


def test_remove_leaves_other_courses(courses):
    remove_course(courses, "CS101")
    assert "MA101" in courses
    assert len(courses) == 1


def test_remove_last_course_leaves_empty_dict():
    courses = {"CS101": {"credits": 3}}
    remove_course(courses, "CS101")
    assert courses == {}


def test_remove_twice_second_fails(courses):
    remove_course(courses, "CS101")
    assert remove_course(courses, "CS101") == (False, "Course not found")


def test_remove_unknown_course(courses):
    assert remove_course(courses, "XX999") == (False, "Course not found")
    assert len(courses) == 2


def test_remove_from_empty_dict():
    assert remove_course({}, "CS101") == (False, "Course not found")


def test_case_sensitive_id(courses):
    assert remove_course(courses, "cs101") == (False, "Course not found")
    assert "CS101" in courses


def test_none_course_id(courses):
    assert remove_course(courses, None) == (False, "Course not found")


def test_none_courses_raises():
    with pytest.raises(TypeError):
        remove_course(None, "CS101")
