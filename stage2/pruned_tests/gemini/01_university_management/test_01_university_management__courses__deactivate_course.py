import pytest
from courses import deactivate_course


def test_deactivate_existing_active_course():
    courses = {
        "CS101": {"title": "Intro to CS", "active": True}
    }
    success, message = deactivate_course(courses, "CS101")
    assert success is True
    assert message == "Course deactivated"
    assert courses["CS101"]["active"] is False


def test_deactivate_already_inactive_course():
    courses = {
        "CS101": {"title": "Intro to CS", "active": False}
    }
    success, message = deactivate_course(courses, "CS101")
    assert success is True
    assert message == "Course deactivated"
    assert courses["CS101"]["active"] is False


def test_deactivate_course_not_found_empty_dict():
    courses = {}
    success, message = deactivate_course(courses, "CS101")
    assert success is False
    assert message == "Course not found"
    assert courses == {}


def test_deactivate_course_not_found_non_empty_dict():
    courses = {
        "MATH201": {"title": "Calculus", "active": True}
    }
    success, message = deactivate_course(courses, "CS101")
    assert success is False
    assert message == "Course not found"
    assert courses["MATH201"]["active"] is True


def test_deactivate_course_does_not_affect_other_courses():
    courses = {
        "CS101": {"title": "Intro to CS", "active": True},
        "MATH201": {"title": "Calculus", "active": True},
        "PHY301": {"title": "Physics", "active": False},
    }
    success, message = deactivate_course(courses, "MATH201")
    assert success is True
    assert message == "Course deactivated"
    assert courses["CS101"]["active"] is True
    assert courses["MATH201"]["active"] is False
    assert courses["PHY301"]["active"] is False


def test_deactivate_course_preserves_other_attributes():
    courses = {
        "CS101": {
            "title": "Intro to CS",
            "credits": 4,
            "instructor": "Dr. Smith",
            "active": True,
        }
    }
    success, message = deactivate_course(courses, "CS101")
    assert success is True
    assert courses["CS101"]["title"] == "Intro to CS"
    assert courses["CS101"]["credits"] == 4
    assert courses["CS101"]["instructor"] == "Dr. Smith"
    assert courses["CS101"]["active"] is False


def test_deactivate_course_without_prior_active_key():
    courses = {
        "CS101": {"title": "Intro to CS"}
    }
    success, message = deactivate_course(courses, "CS101")
    assert success is True
    assert message == "Course deactivated"
    assert courses["CS101"]["active"] is False


def test_deactivate_course_with_integer_id():
    courses = {
        101: {"title": "Intro to CS", "active": True}
    }
    success, message = deactivate_course(courses, 101)
    assert success is True
    assert message == "Course deactivated"
    assert courses[101]["active"] is False


def test_deactivate_course_none_key_not_found():
    courses = {
        "CS101": {"title": "Intro to CS", "active": True}
    }
    success, message = deactivate_course(courses, None)
    assert success is False
    assert message == "Course not found"
    assert courses["CS101"]["active"] is True


def test_deactivate_course_none_key_when_present():
    courses = {
        None: {"title": "Unnamed Course", "active": True}
    }
    success, message = deactivate_course(courses, None)
    assert success is True
    assert message == "Course deactivated"
    assert courses[None]["active"] is False
