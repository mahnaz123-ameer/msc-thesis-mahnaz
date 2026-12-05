import pytest

from courses import calculate_course_fill_rate


def course(enrolled, max_students):
    return {"name": "X", "credits": 3, "max_students": max_students, "enrolled": enrolled, "active": True}


def test_half_full():
    courses = {"C": course(["S1", "S2"], 4)}
    assert calculate_course_fill_rate(courses, "C") == 50.0


def test_empty_course():
    assert calculate_course_fill_rate({"C": course([], 40)}, "C") == 0.0


def test_full_course():
    assert calculate_course_fill_rate({"C": course(["a", "b"], 2)}, "C") == 100.0


def test_over_capacity():
    assert calculate_course_fill_rate({"C": course(["a", "b", "c"], 2)}, "C") == 150.0


def test_rounding():
    assert calculate_course_fill_rate({"C": course(["a"], 3)}, "C") == 33.33


def test_rounding_two_thirds():
    assert calculate_course_fill_rate({"C": course(["a", "b"], 3)}, "C") == 66.67


def test_zero_max_students():
    assert calculate_course_fill_rate({"C": course(["a"], 0)}, "C") == 0.0


def test_unknown_course_returns_none():
    assert calculate_course_fill_rate({"C": course([], 1)}, "X") is None


def test_empty_courses():
    assert calculate_course_fill_rate({}, "C") is None


def test_returns_float():
    assert isinstance(calculate_course_fill_rate({"C": course(["a"], 4)}, "C"), float)


def test_missing_key_raises():
    with pytest.raises(KeyError):
        calculate_course_fill_rate({"C": {"enrolled": []}}, "C")


def test_none_courses_raises():
    with pytest.raises(TypeError):
        calculate_course_fill_rate(None, "C")
