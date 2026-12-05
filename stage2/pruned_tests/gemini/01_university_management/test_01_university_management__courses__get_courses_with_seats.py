from courses import get_courses_with_seats
import pytest


def test_get_courses_with_seats_normal():
    courses = {
        "CS101": {
            "active": True,
            "enrolled": ["Alice", "Bob"],
            "max_students": 5,
        },
        "MATH101": {
            "active": True,
            "enrolled": ["Charlie", "Dave", "Eve"],
            "max_students": 3,
        },
    }
    result = get_courses_with_seats(courses)
    assert result == {
        "CS101": {
            "active": True,
            "enrolled": ["Alice", "Bob"],
            "max_students": 5,
        }
    }


def test_get_courses_with_seats_all_full():
    courses = {
        "PHYS101": {
            "active": True,
            "enrolled": ["Alice", "Bob"],
            "max_students": 2,
        }
    }
    result = get_courses_with_seats(courses)
    assert result == {}


def test_get_courses_with_seats_inactive_course():
    courses = {
        "CHEM101": {
            "active": False,
            "enrolled": ["Alice"],
            "max_students": 30,
        }
    }
    result = get_courses_with_seats(courses)
    assert result == {}


def test_get_courses_with_seats_mixed():
    courses = {
        "BIO101": {
            "active": True,
            "enrolled": ["Alice"],
            "max_students": 3,
        },  # Has seats, active
        "HIST101": {
            "active": True,
            "enrolled": ["Bob", "Charlie"],
            "max_students": 2,
        },  # Full, active
        "ART101": {
            "active": False,
            "enrolled": [],
            "max_students": 10,
        },  # Has seats, inactive
        "ENG101": {
            "active": True,
            "enrolled": [],
            "max_students": 0,
        },  # Zero capacity, active
    }
    result = get_courses_with_seats(courses)
    assert result == {
        "BIO101": {
            "active": True,
            "enrolled": ["Alice"],
            "max_students": 3,
        }
    }


def test_get_courses_with_seats_empty_input():
    courses = {}
    result = get_courses_with_seats(courses)
    assert result == {}
