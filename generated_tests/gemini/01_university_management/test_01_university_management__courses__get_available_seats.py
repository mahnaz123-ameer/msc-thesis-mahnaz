import pytest
from courses import get_available_seats


def test_course_not_found_returns_zero():
    courses = {
        "CS101": {"max_students": 30, "enrolled": ["alice", "bob"]},
    }
    assert get_available_seats(courses, "MATH201") == 0


def test_course_not_found_in_empty_catalog():
    courses = {}
    assert get_available_seats(courses, "CS101") == 0


def test_empty_course_all_seats_available():
    courses = {
        "CS101": {"max_students": 30, "enrolled": []},
    }
    assert get_available_seats(courses, "CS101") == 30


def test_partially_enrolled_course():
    courses = {
        "CS101": {"max_students": 50, "enrolled": ["student1", "student2", "student3"]},
    }
    assert get_available_seats(courses, "CS101") == 47


def test_fully_enrolled_course():
    courses = {
        "CS101": {"max_students": 3, "enrolled": ["student1", "student2", "student3"]},
    }
    assert get_available_seats(courses, "CS101") == 0


def test_over_enrolled_course_returns_negative():
    courses = {
        "CS101": {
            "max_students": 2,
            "enrolled": ["student1", "student2", "student3", "student4"],
        },
    }
    assert get_available_seats(courses, "CS101") == -2


def test_zero_capacity_course():
    courses = {
        "CS101": {"max_students": 0, "enrolled": []},
        "CS102": {"max_students": 0, "enrolled": ["student1"]},
    }
    assert get_available_seats(courses, "CS101") == 0
    assert get_available_seats(courses, "CS102") == -1


def test_course_id_with_integer_keys():
    courses = {
        101: {"max_students": 25, "enrolled": ["s1", "s2"]},
        102: {"max_students": 15, "enrolled": []},
    }
    assert get_available_seats(courses, 101) == 23
    assert get_available_seats(courses, 999) == 0


def test_enrolled_as_set_or_tuple():
    courses = {
        "CS101": {"max_students": 10, "enrolled": ("alice", "bob")},
        "CS102": {"max_students": 10, "enrolled": {"alice", "bob", "charlie"}},
    }
    assert get_available_seats(courses, "CS101") == 8
    assert get_available_seats(courses, "CS102") == 7


def test_missing_max_students_key_raises_key_error():
    courses = {
        "CS101": {"enrolled": ["student1"]},
    }
    with pytest.raises(KeyError):
        get_available_seats(courses, "CS101")


def test_missing_enrolled_key_raises_key_error():
    courses = {
        "CS101": {"max_students": 30},
    }
    with pytest.raises(KeyError):
        get_available_seats(courses, "CS101")


def test_invalid_enrolled_type_raises_type_error():
    courses = {
        "CS101": {"max_students": 30, "enrolled": 123},
    }
    with pytest.raises(TypeError):
        get_available_seats(courses, "CS101")


def test_none_courses_raises_type_error():
    with pytest.raises(TypeError):
        get_available_seats(None, "CS101")
