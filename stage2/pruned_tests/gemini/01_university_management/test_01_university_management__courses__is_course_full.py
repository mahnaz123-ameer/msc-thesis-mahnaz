import pytest
from courses import is_course_full


def test_course_not_full():
    courses = {
        "CS101": {
            "enrolled": ["student1", "student2"],
            "max_students": 5,
        }
    }
    assert is_course_full(courses, "CS101") is False


def test_course_exactly_full():
    courses = {
        "CS101": {
            "enrolled": ["student1", "student2", "student3"],
            "max_students": 3,
        }
    }
    assert is_course_full(courses, "CS101") is True


def test_course_over_capacity():
    courses = {
        "CS101": {
            "enrolled": ["student1", "student2", "student3", "student4"],
            "max_students": 3,
        }
    }
    assert is_course_full(courses, "CS101") is True


def test_course_not_found():
    courses = {
        "CS101": {
            "enrolled": ["student1"],
            "max_students": 10,
        }
    }
    assert is_course_full(courses, "MATH201") is False


def test_empty_courses_dict():
    assert is_course_full({}, "CS101") is False


def test_zero_capacity_empty_enrolled():
    courses = {
        "CS101": {
            "enrolled": [],
            "max_students": 0,
        }
    }
    assert is_course_full(courses, "CS101") is True


def test_zero_capacity_with_enrolled():
    courses = {
        "CS101": {
            "enrolled": ["student1"],
            "max_students": 0,
        }
    }
    assert is_course_full(courses, "CS101") is True


def test_enrolled_as_set():
    courses = {
        "CS101": {
            "enrolled": {"student1", "student2"},
            "max_students": 2,
        }
    }
    assert is_course_full(courses, "CS101") is True


def test_integer_course_id():
    courses = {
        101: {
            "enrolled": [1, 2],
            "max_students": 5,
        }
    }
    assert is_course_full(courses, 101) is False
    assert is_course_full(courses, 999) is False


def test_missing_enrolled_key_raises_key_error():
    courses = {
        "CS101": {
            "max_students": 10,
        }
    }
    with pytest.raises(KeyError):
        is_course_full(courses, "CS101")


def test_missing_max_students_key_raises_key_error():
    courses = {
        "CS101": {
            "enrolled": ["student1"],
        }
    }
    with pytest.raises(KeyError):
        is_course_full(courses, "CS101")


def test_invalid_enrolled_type_raises_type_error():
    courses = {
        "CS101": {
            "enrolled": 12345,  # int has no len()
            "max_students": 10,
        }
    }
    with pytest.raises(TypeError):
        is_course_full(courses, "CS101")


def test_incompatible_max_students_type_raises_type_error():
    courses = {
        "CS101": {
            "enrolled": ["student1"],
            "max_students": "unlimited",  # Cannot compare int >= str
        }
    }
    with pytest.raises(TypeError):
        is_course_full(courses, "CS101")


def test_course_entry_not_subscriptable_raises_type_error():
    courses = {
        "CS101": None
    }
    with pytest.raises(TypeError):
        is_course_full(courses, "CS101")
