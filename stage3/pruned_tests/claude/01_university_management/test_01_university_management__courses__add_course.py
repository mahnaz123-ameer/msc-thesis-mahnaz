import pytest

from courses import add_course


def test_add_course_success():
    courses = {}
    assert add_course(courses, "CS101", "Intro CS", 3) == (True, "Course added")
    assert courses["CS101"] == {
        "name": "Intro CS",
        "credits": 3,
        "max_students": 40,
        "enrolled": [],
        "active": True,
    }


def test_custom_max_students():
    courses = {}
    add_course(courses, "CS101", "Intro", 3, max_students=10)
    assert courses["CS101"]["max_students"] == 10


def test_duplicate_course_rejected():
    courses = {}
    add_course(courses, "CS101", "Intro", 3)
    assert add_course(courses, "CS101", "Other", 4) == (False, "Course already exists")
    assert courses["CS101"]["name"] == "Intro"


def test_zero_credits_rejected():
    courses = {}
    assert add_course(courses, "C", "N", 0) == (False, "Credits must be positive")
    assert courses == {}


def test_negative_credits_rejected():
    assert add_course({}, "C", "N", -1) == (False, "Credits must be positive")


def test_zero_max_students_rejected():
    courses = {}
    assert add_course(courses, "C", "N", 3, max_students=0) == (False, "Max students must be positive")
    assert courses == {}


def test_negative_max_students_rejected():
    assert add_course({}, "C", "N", 3, max_students=-5) == (False, "Max students must be positive")


def test_duplicate_checked_before_credits():
    courses = {"C": {}}
    assert add_course(courses, "C", "N", 0) == (False, "Course already exists")


def test_credits_checked_before_max_students():
    assert add_course({}, "C", "N", 0, max_students=0) == (False, "Credits must be positive")


def test_fractional_credits():
    courses = {}
    assert add_course(courses, "C", "N", 0.5)[0] is True
    assert courses["C"]["credits"] == 0.5


def test_max_students_one():
    courses = {}
    assert add_course(courses, "C", "N", 1, max_students=1) == (True, "Course added")


def test_enrolled_lists_are_independent():
    courses = {}
    add_course(courses, "A", "A", 1)
    add_course(courses, "B", "B", 1)
    courses["A"]["enrolled"].append("S1")
    assert courses["B"]["enrolled"] == []


def test_multiple_courses():
    courses = {}
    add_course(courses, "A", "A", 1)
    add_course(courses, "B", "B", 2)
    assert set(courses) == {"A", "B"}


def test_empty_name_allowed():
    courses = {}
    assert add_course(courses, "C", "", 3)[0] is True


def test_credits_none_raises():
    with pytest.raises(TypeError):
        add_course({}, "C", "N", None)


def test_credits_string_raises():
    with pytest.raises(TypeError):
        add_course({}, "C", "N", "3")


def test_courses_none_raises():
    with pytest.raises(TypeError):
        add_course(None, "C", "N", 3)
