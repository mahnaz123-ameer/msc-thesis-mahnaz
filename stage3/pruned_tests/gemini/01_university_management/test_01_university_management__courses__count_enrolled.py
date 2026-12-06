import pytest
from courses import count_enrolled


def test_count_enrolled_normal():
    courses = {
        "CS101": {"name": "Intro to CS", "enrolled": ["alice", "bob", "charlie"]}
    }
    assert count_enrolled(courses, "CS101") == 3


def test_count_enrolled_single_student():
    courses = {
        "MATH201": {"name": "Calculus I", "enrolled": ["student_1"]}
    }
    assert count_enrolled(courses, "MATH201") == 1


def test_count_enrolled_empty_list():
    courses = {
        "ENG100": {"name": "English Composition", "enrolled": []}
    }
    assert count_enrolled(courses, "ENG100") == 0


def test_count_enrolled_course_not_found():
    courses = {
        "CS101": {"name": "Intro to CS", "enrolled": ["alice"]}
    }
    assert count_enrolled(courses, "PHYS101") == 0


def test_count_enrolled_empty_courses_dict():
    courses = {}
    assert count_enrolled(courses, "CS101") == 0


def test_count_enrolled_multiple_courses():
    courses = {
        "CS101": {"enrolled": ["alice", "bob"]},
        "CS102": {"enrolled": ["charlie", "david", "eve"]},
        "MATH101": {"enrolled": []},
    }
    assert count_enrolled(courses, "CS101") == 2
    assert count_enrolled(courses, "CS102") == 3
    assert count_enrolled(courses, "MATH101") == 0


def test_count_enrolled_different_iterable_types():
    courses = {
        "SET101": {"enrolled": {"student1", "student2"}},
        "TUP101": {"enrolled": ("student1", "student2", "student3")},
    }
    assert count_enrolled(courses, "SET101") == 2
    assert count_enrolled(courses, "TUP101") == 3


def test_count_enrolled_non_string_course_id():
    courses = {
        101: {"enrolled": ["alice", "bob"]},
    }
    assert count_enrolled(courses, 101) == 2
    assert count_enrolled(courses, 999) == 0


def test_count_enrolled_missing_enrolled_key():
    courses = {
        "CS101": {"name": "Intro to CS"}
    }
    with pytest.raises(KeyError):
        count_enrolled(courses, "CS101")


def test_count_enrolled_invalid_enrolled_type():
    courses = {
        "CS101": {"enrolled": 123},
        "CS102": {"enrolled": None},
    }
    with pytest.raises(TypeError):
        count_enrolled(courses, "CS101")
    with pytest.raises(TypeError):
        count_enrolled(courses, "CS102")


def test_count_enrolled_invalid_courses_container():
    with pytest.raises(TypeError):
        count_enrolled(None, "CS101")
    with pytest.raises(TypeError):
        count_enrolled(42, "CS101")
