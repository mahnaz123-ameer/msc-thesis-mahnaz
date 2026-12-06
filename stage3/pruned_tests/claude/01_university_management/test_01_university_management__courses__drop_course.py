import pytest

from courses import drop_course


def make_courses():
    return {
        "CS101": {"name": "CS", "credits": 3, "max_students": 40, "enrolled": ["S1", "S2"], "active": True},
        "MA101": {"name": "Math", "credits": 3, "max_students": 40, "enrolled": [], "active": True},
    }


def test_drop_success():
    courses = make_courses()
    assert drop_course(courses, "S1", "CS101") == (True, "Course dropped")
    assert courses["CS101"]["enrolled"] == ["S2"]


def test_course_not_found():
    courses = make_courses()
    assert drop_course(courses, "S1", "XX") == (False, "Course not found")


def test_student_not_enrolled():
    courses = make_courses()
    assert drop_course(courses, "S9", "CS101") == (False, "Student not enrolled in this course")
    assert courses["CS101"]["enrolled"] == ["S1", "S2"]


def test_empty_enrolled():
    assert drop_course(make_courses(), "S1", "MA101") == (False, "Student not enrolled in this course")


def test_drop_twice():
    courses = make_courses()
    drop_course(courses, "S1", "CS101")
    assert drop_course(courses, "S1", "CS101") == (False, "Student not enrolled in this course")


def test_drop_all_students():
    courses = make_courses()
    drop_course(courses, "S1", "CS101")
    drop_course(courses, "S2", "CS101")
    assert courses["CS101"]["enrolled"] == []


def test_duplicate_enrollment_removes_only_one():
    courses = make_courses()
    courses["CS101"]["enrolled"] = ["S1", "S1"]
    drop_course(courses, "S1", "CS101")
    assert courses["CS101"]["enrolled"] == ["S1"]


def test_other_courses_untouched():
    courses = make_courses()
    courses["MA101"]["enrolled"] = ["S1"]
    drop_course(courses, "S1", "CS101")
    assert courses["MA101"]["enrolled"] == ["S1"]


def test_empty_courses():
    assert drop_course({}, "S1", "CS101") == (False, "Course not found")


def test_none_courses_raises():
    with pytest.raises(TypeError):
        drop_course(None, "S1", "CS101")


def test_missing_enrolled_key_raises():
    with pytest.raises(KeyError):
        drop_course({"C": {}}, "S1", "C")
