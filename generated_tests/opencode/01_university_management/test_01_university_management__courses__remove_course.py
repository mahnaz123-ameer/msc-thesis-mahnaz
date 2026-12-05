import pytest

from courses import remove_course


def test_remove_existing_course_returns_success_tuple():
    courses = {"CS101": {"title": "Introduction to Computer Science"}}

    result = remove_course(courses, "CS101")

    assert result == (True, "Course removed")


def test_remove_existing_course_deletes_it_from_dict():
    courses = {
        "CS101": {"title": "Introduction to Computer Science"},
        "CS102": {"title": "Data Structures"},
    }

    remove_course(courses, "CS101")

    assert "CS101" not in courses
    assert courses == {"CS102": {"title": "Data Structures"}}


def test_remove_missing_course_returns_not_found():
    courses = {"CS101": {"title": "Introduction to Computer Science"}}

    result = remove_course(courses, "CS999")

    assert result == (False, "Course not found")


def test_remove_missing_course_does_not_modify_dict():
    courses = {"CS101": {"title": "Introduction to Computer Science"}}
    original = courses.copy()

    remove_course(courses, "CS999")

    assert courses == original


def test_remove_course_from_empty_dict():
    courses = {}

    result = remove_course(courses, "CS101")

    assert result == (False, "Course not found")
    assert courses == {}


def test_remove_course_with_integer_id():
    courses = {1: "Course One", 2: "Course Two"}

    result = remove_course(courses, 1)

    assert result == (True, "Course removed")
    assert courses == {2: "Course Two"}


def test_remove_course_with_zero_id():
    courses = {0: "Course Zero", 1: "Course One"}

    result = remove_course(courses, 0)

    assert result == (True, "Course removed")
    assert 0 not in courses
    assert courses == {1: "Course One"}


def test_remove_course_with_empty_string_id():
    courses = {"": "Course with empty ID"}

    result = remove_course(courses, "")

    assert result == (True, "Course removed")
    assert courses == {}


def test_remove_course_with_none_id_when_present():
    courses = {None: "Course without ID"}

    result = remove_course(courses, None)

    assert result == (True, "Course removed")
    assert courses == {}


def test_remove_course_with_none_id_when_absent():
    courses = {"CS101": "Course One"}
    original = courses.copy()

    result = remove_course(courses, None)

    assert result == (False, "Course not found")
    assert courses == original


def test_remove_same_course_twice():
    courses = {"CS101": "Course One"}

    first_result = remove_course(courses, "CS101")
    second_result = remove_course(courses, "CS101")

    assert first_result == (True, "Course removed")
    assert second_result == (False, "Course not found")
    assert courses == {}


def test_remove_course_does_not_remove_other_courses():
    courses = {"CS101": "One", "CS102": "Two", "CS103": "Three"}

    remove_course(courses, "CS102")

    assert courses == {"CS101": "One", "CS103": "Three"}


def test_remove_course_with_falsy_values():
    courses = {
        "none": None,
        "false": False,
        "zero": 0,
        "empty": "",
        "list": [],
    }

    result = remove_course(courses, "false")

    assert result == (True, "Course removed")
    assert courses == {
        "none": None,
        "zero": 0,
        "empty": "",
        "list": [],
    }


def test_remove_course_distinguishes_integer_and_string_ids():
    courses = {1: "Integer ID", "1": "String ID"}

    result = remove_course(courses, "1")

    assert result == (True, "Course removed")
    assert courses == {1: "Integer ID"}


def test_remove_course_with_unhashable_course_id_raises_type_error():
    courses = {"CS101": "Course One"}

    with pytest.raises(TypeError):
        remove_course(courses, ["CS101"])


def test_remove_course_with_none_courses_raises_type_error():
    with pytest.raises(TypeError):
        remove_course(None, "CS101")


def test_remove_course_returns_tuple_with_correct_types():
    courses = {"CS101": "Course One"}

    result = remove_course(courses, "CS101")

    assert isinstance(result, tuple)
    assert len(result) == 2
    assert isinstance(result[0], bool)
    assert isinstance(result[1], str)
