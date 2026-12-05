import pytest
from courses import remove_course


def test_remove_course_success_single():
    courses = {"CS101": {"name": "Intro to Computer Science", "credits": 3}}
    success, message = remove_course(courses, "CS101")

    assert success is True
    assert message == "Course removed"
    assert "CS101" not in courses
    assert len(courses) == 0


def test_remove_course_success_multiple():
    courses = {
        "CS101": {"name": "Intro to Computer Science"},
        "MATH201": {"name": "Calculus I"},
        "ENG102": {"name": "Literature"},
    }
    success, message = remove_course(courses, "MATH201")

    assert success is True
    assert message == "Course removed"
    assert "MATH201" not in courses
    assert "CS101" in courses
    assert "ENG102" in courses
    assert len(courses) == 2


def test_remove_course_not_found_empty_courses():
    courses = {}
    success, message = remove_course(courses, "CS101")

    assert success is False
    assert message == "Course not found"
    assert len(courses) == 0


def test_remove_course_not_found_non_empty_courses():
    courses = {"CS101": {"name": "Intro to Computer Science"}}
    success, message = remove_course(courses, "CS102")

    assert success is False
    assert message == "Course not found"
    assert "CS101" in courses
    assert len(courses) == 1


def test_remove_course_case_sensitive():
    courses = {"cs101": {"name": "Intro to Computer Science"}}
    success, message = remove_course(courses, "CS101")

    assert success is False
    assert message == "Course not found"
    assert "cs101" in courses


def test_remove_course_with_integer_id():
    courses = {101: "Intro to CS", 102: "Data Structures"}
    success, message = remove_course(courses, 101)

    assert success is True
    assert message == "Course removed"
    assert 101 not in courses
    assert 102 in courses


def test_remove_course_with_none_value():
    courses = {"CS101": None}
    success, message = remove_course(courses, "CS101")

    assert success is True
    assert message == "Course removed"
    assert "CS101" not in courses


def test_remove_course_unhashable_id_raises_type_error():
    courses = {"CS101": "Intro to CS"}
    with pytest.raises(TypeError):
        remove_course(courses, ["CS101"])


def test_remove_course_invalid_courses_container_raises_type_error():
    with pytest.raises(TypeError):
        remove_course(None, "CS101")

    with pytest.raises(TypeError):
        remove_course(12345, "CS101")
