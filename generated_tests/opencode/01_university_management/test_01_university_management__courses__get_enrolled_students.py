import pytest

from courses import get_enrolled_students


@pytest.fixture
def sample_courses():
    return {
        "CS101": {
            "title": "Introduction to Computer Science",
            "enrolled": ["Alice", "Bob"],
        },
        "CS102": {
            "title": "Data Structures",
            "enrolled": ["Charlie"],
        },
        "CS103": {
            "title": "Empty Course",
            "enrolled": [],
        },
    }


def test_returns_enrolled_students_for_existing_course(sample_courses):
    assert get_enrolled_students(sample_courses, "CS101") == ["Alice", "Bob"]


def test_returns_enrolled_students_for_another_existing_course(sample_courses):
    assert get_enrolled_students(sample_courses, "CS102") == ["Charlie"]


def test_returns_empty_list_when_course_has_no_enrolled_students(sample_courses):
    assert get_enrolled_students(sample_courses, "CS103") == []


def test_returns_empty_list_for_unknown_course(sample_courses):
    assert get_enrolled_students(sample_courses, "UNKNOWN") == []


def test_returns_empty_list_for_empty_courses_mapping():
    assert get_enrolled_students({}, "CS101") == []


def test_returns_empty_list_for_empty_string_course_id():
    assert get_enrolled_students({"CS101": {"enrolled": ["Alice"]}}, "") == []


def test_returns_empty_list_for_none_course_id():
    courses = {"CS101": {"enrolled": ["Alice"]}}
    assert get_enrolled_students(courses, None) == []


def test_returns_single_student_list():
    courses = {"MATH101": {"enrolled": ["Dana"]}}
    assert get_enrolled_students(courses, "MATH101") == ["Dana"]


def test_returns_students_with_complex_records():
    students = [
        {"id": 1, "name": "Alice"},
        {"id": 2, "name": "Bob"},
    ]
    courses = {"CS101": {"enrolled": students}}
    assert get_enrolled_students(courses, "CS101") == students


def test_does_not_modify_courses_mapping(sample_courses):
    original_enrolled = list(sample_courses["CS101"]["enrolled"])

    get_enrolled_students(sample_courses, "CS101")

    assert sample_courses["CS101"]["enrolled"] == original_enrolled


def test_raises_key_error_when_enrolled_key_is_missing():
    courses = {"CS101": {"title": "Missing Enrollment Data"}}

    with pytest.raises(KeyError):
        get_enrolled_students(courses, "CS101")


def test_raises_type_error_when_courses_is_none():
    with pytest.raises(TypeError):
        get_enrolled_students(None, "CS101")


def test_raises_type_error_when_course_id_is_unhashable():
    courses = {"CS101": {"enrolled": ["Alice"]}}

    with pytest.raises(TypeError):
        get_enrolled_students(courses, ["CS101"])
