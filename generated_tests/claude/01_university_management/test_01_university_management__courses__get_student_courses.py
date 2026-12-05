import pytest
from courses import get_student_courses


@pytest.fixture
def courses():
    return {
        "CS101": {"active": True, "enrolled": ["S1", "S2"], "max_students": 30},
        "MA201": {"active": True, "enrolled": ["S2"], "max_students": 20},
        "PH301": {"active": False, "enrolled": ["S1", "S3"], "max_students": 10},
    }


def test_student_in_multiple_courses(courses):
    assert get_student_courses(courses, "S1") == ["CS101", "PH301"]


def test_student_in_two_courses_order_preserved(courses):
    assert get_student_courses(courses, "S2") == ["CS101", "MA201"]


def test_student_in_single_course(courses):
    assert get_student_courses(courses, "S3") == ["PH301"]


def test_student_not_enrolled_anywhere(courses):
    assert get_student_courses(courses, "S99") == []


def test_inactive_courses_are_included(courses):
    assert "PH301" in get_student_courses(courses, "S3")


def test_empty_courses_dict():
    assert get_student_courses({}, "S1") == []


def test_course_with_empty_enrollment():
    courses = {"X": {"enrolled": []}}
    assert get_student_courses(courses, "S1") == []


def test_returns_list_type(courses):
    assert isinstance(get_student_courses(courses, "S1"), list)


def test_student_id_type_matters():
    courses = {"X": {"enrolled": [1, 2]}}
    assert get_student_courses(courses, "1") == []
    assert get_student_courses(courses, 1) == ["X"]


def test_none_student_id_not_found(courses):
    assert get_student_courses(courses, None) == []


def test_does_not_modify_courses(courses):
    before = {k: list(v["enrolled"]) for k, v in courses.items()}
    get_student_courses(courses, "S1")
    after = {k: list(v["enrolled"]) for k, v in courses.items()}
    assert before == after


def test_enrolled_as_set_works():
    courses = {"X": {"enrolled": {"S1"}}}
    assert get_student_courses(courses, "S1") == ["X"]


def test_missing_enrolled_key_raises_keyerror():
    with pytest.raises(KeyError):
        get_student_courses({"X": {"active": True}}, "S1")


def test_none_courses_raises_attribute_error():
    with pytest.raises(AttributeError):
        get_student_courses(None, "S1")


def test_enrolled_none_raises_type_error():
    with pytest.raises(TypeError):
        get_student_courses({"X": {"enrolled": None}}, "S1")
