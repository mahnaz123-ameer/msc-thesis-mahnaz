import pytest
from courses import get_enrolled_students


def test_get_enrolled_students_success():
    courses = {
        "CS101": {
            "name": "Intro to CS",
            "enrolled": ["Alice", "Bob", "Charlie"],
        }
    }
    result = get_enrolled_students(courses, "CS101")
    assert result == ["Alice", "Bob", "Charlie"]


def test_get_enrolled_students_empty_list():
    courses = {
        "MATH201": {
            "name": "Linear Algebra",
            "enrolled": [],
        }
    }
    result = get_enrolled_students(courses, "MATH201")
    assert result == []


def test_get_enrolled_students_course_not_found():
    courses = {
        "CS101": {
            "name": "Intro to CS",
            "enrolled": ["Alice"],
        }
    }
    result = get_enrolled_students(courses, "NONEXISTENT")
    assert result == []


def test_get_enrolled_students_empty_courses_dict():
    courses = {}
    result = get_enrolled_students(courses, "CS101")
    assert result == []


def test_get_enrolled_students_multiple_courses():
    courses = {
        "CS101": {"enrolled": ["Alice"]},
        "CS102": {"enrolled": ["Bob", "Charlie"]},
        "CS103": {"enrolled": ["David"]},
    }
    assert get_enrolled_students(courses, "CS102") == ["Bob", "Charlie"]


def test_get_enrolled_students_integer_course_id():
    courses = {
        101: {"enrolled": [1001, 1002]},
        102: {"enrolled": [1003]},
    }
    assert get_enrolled_students(courses, 101) == [1001, 1002]
    assert get_enrolled_students(courses, 999) == []


def test_get_enrolled_students_dict_student_objects():
    student_a = {"id": 1, "name": "Alice"}
    student_b = {"id": 2, "name": "Bob"}
    courses = {
        "PHYS101": {"enrolled": [student_a, student_b]}
    }
    result = get_enrolled_students(courses, "PHYS101")
    assert result == [student_a, student_b]


def test_get_enrolled_students_missing_enrolled_key():
    courses = {
        "CS101": {"name": "Intro to CS"}
    }
    with pytest.raises(KeyError):
        get_enrolled_students(courses, "CS101")


def test_get_enrolled_students_course_value_not_subscriptable():
    courses = {
        "CS101": None
    }
    with pytest.raises(TypeError):
        get_enrolled_students(courses, "CS101")


def test_get_enrolled_students_courses_none():
    with pytest.raises(TypeError):
        get_enrolled_students(None, "CS101")
