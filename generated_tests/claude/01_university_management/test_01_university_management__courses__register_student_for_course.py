import pytest
from courses import register_student_for_course


@pytest.fixture
def courses():
    return {
        "CS101": {"active": True, "enrolled": ["S1"], "max_students": 2},
        "MA201": {"active": False, "enrolled": [], "max_students": 10},
        "PH301": {"active": True, "enrolled": ["S1", "S2"], "max_students": 2},
    }


def test_successful_registration(courses):
    assert register_student_for_course(courses, "S2", "CS101") == (True, "Registered successfully")
    assert courses["CS101"]["enrolled"] == ["S1", "S2"]


def test_course_not_found(courses):
    assert register_student_for_course(courses, "S2", "XX999") == (False, "Course not found")


def test_course_not_active(courses):
    assert register_student_for_course(courses, "S2", "MA201") == (False, "Course is not active")
    assert courses["MA201"]["enrolled"] == []


def test_student_already_enrolled(courses):
    assert register_student_for_course(courses, "S1", "CS101") == (False, "Student already enrolled")
    assert courses["CS101"]["enrolled"] == ["S1"]


def test_course_full(courses):
    assert register_student_for_course(courses, "S3", "PH301") == (False, "Course is full")
    assert courses["PH301"]["enrolled"] == ["S1", "S2"]


def test_already_enrolled_checked_before_full(courses):
    assert register_student_for_course(courses, "S1", "PH301") == (False, "Student already enrolled")


def test_inactive_checked_before_enrolled():
    courses = {"X": {"active": False, "enrolled": ["S1"], "max_students": 1}}
    assert register_student_for_course(courses, "S1", "X") == (False, "Course is not active")


def test_fill_to_capacity_then_full(courses):
    assert register_student_for_course(courses, "S2", "CS101")[0] is True
    assert register_student_for_course(courses, "S3", "CS101") == (False, "Course is full")


def test_register_twice_second_fails(courses):
    courses["CS101"]["max_students"] = 10
    assert register_student_for_course(courses, "S5", "CS101")[0] is True
    assert register_student_for_course(courses, "S5", "CS101") == (False, "Student already enrolled")


def test_zero_capacity_course_is_full():
    courses = {"X": {"active": True, "enrolled": [], "max_students": 0}}
    assert register_student_for_course(courses, "S1", "X") == (False, "Course is full")


def test_empty_courses_dict():
    assert register_student_for_course({}, "S1", "X") == (False, "Course not found")


def test_return_is_tuple_of_two(courses):
    result = register_student_for_course(courses, "S9", "CS101")
    assert isinstance(result, tuple)
    assert len(result) == 2


def test_other_courses_unaffected(courses):
    register_student_for_course(courses, "S2", "CS101")
    assert courses["PH301"]["enrolled"] == ["S1", "S2"]
    assert courses["MA201"]["enrolled"] == []


def test_none_course_id_not_found(courses):
    assert register_student_for_course(courses, "S1", None) == (False, "Course not found")


def test_none_courses_raises_type_error():
    with pytest.raises(TypeError):
        register_student_for_course(None, "S1", "X")


def test_missing_active_key_raises_keyerror():
    courses = {"X": {"enrolled": [], "max_students": 2}}
    with pytest.raises(KeyError):
        register_student_for_course(courses, "S1", "X")


def test_unhashable_course_id_raises_type_error(courses):
    with pytest.raises(TypeError):
        register_student_for_course(courses, "S1", ["CS101"])
