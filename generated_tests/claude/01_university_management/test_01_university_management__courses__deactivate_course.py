import pytest
from courses import deactivate_course


@pytest.fixture
def courses():
    return {
        "CS101": {"credits": 3, "enrolled": ["S1"], "max_students": 30, "active": True},
        "MA101": {"credits": 4, "enrolled": [], "max_students": 30, "active": False},
    }


def test_deactivate_existing_active_course(courses):
    assert deactivate_course(courses, "CS101") == (True, "Course deactivated")
    assert courses["CS101"]["active"] is False


def test_deactivate_already_inactive_course(courses):
    assert deactivate_course(courses, "MA101") == (True, "Course deactivated")
    assert courses["MA101"]["active"] is False


def test_deactivate_twice(courses):
    deactivate_course(courses, "CS101")
    assert deactivate_course(courses, "CS101") == (True, "Course deactivated")
    assert courses["CS101"]["active"] is False


def test_deactivate_keeps_other_fields(courses):
    deactivate_course(courses, "CS101")
    assert courses["CS101"]["enrolled"] == ["S1"]
    assert courses["CS101"]["credits"] == 3


def test_deactivate_does_not_affect_other_courses():
    courses = {
        "CS101": {"active": True},
        "PH101": {"active": True},
    }
    deactivate_course(courses, "CS101")
    assert courses["PH101"]["active"] is True


def test_course_without_active_key_gets_it_set():
    courses = {"CS101": {"credits": 3}}
    assert deactivate_course(courses, "CS101") == (True, "Course deactivated")
    assert courses["CS101"]["active"] is False


def test_unknown_course_returns_not_found(courses):
    assert deactivate_course(courses, "XX999") == (False, "Course not found")


def test_unknown_course_does_not_add_entry(courses):
    deactivate_course(courses, "XX999")
    assert "XX999" not in courses
    assert len(courses) == 2


def test_empty_courses_returns_not_found():
    assert deactivate_course({}, "CS101") == (False, "Course not found")


def test_none_course_id_returns_not_found(courses):
    assert deactivate_course(courses, None) == (False, "Course not found")


def test_none_courses_raises():
    with pytest.raises(TypeError):
        deactivate_course(None, "CS101")
