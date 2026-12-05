import pytest

from courses import deactivate_course


def test_deactivate_course_sets_active_to_false_and_returns_success():
    courses = {
        "CS101": {
            "title": "Introduction to Computer Science",
            "active": True,
        }
    }

    result = deactivate_course(courses, "CS101")

    assert result == (True, "Course deactivated")
    assert courses["CS101"]["active"] is False


def test_deactivate_course_preserves_other_course_fields():
    courses = {
        "CS101": {
            "title": "Introduction to Computer Science",
            "credits": 3,
            "active": True,
        }
    }

    result = deactivate_course(courses, "CS101")

    assert result == (True, "Course deactivated")
    assert courses["CS101"] == {
        "title": "Introduction to Computer Science",
        "credits": 3,
        "active": False,
    }


def test_deactivate_course_does_not_modify_other_courses():
    courses = {
        "CS101": {"active": True},
        "CS102": {"active": True},
    }

    deactivate_course(courses, "CS101")

    assert courses["CS101"]["active"] is False
    assert courses["CS102"]["active"] is True


def test_deactivate_course_returns_false_when_course_does_not_exist():
    courses = {
        "CS101": {"active": True},
    }

    result = deactivate_course(courses, "MISSING")

    assert result == (False, "Course not found")
    assert courses == {"CS101": {"active": True}}


def test_deactivate_course_returns_false_for_empty_course_mapping():
    courses = {}

    result = deactivate_course(courses, "CS101")

    assert result == (False, "Course not found")
    assert courses == {}


@pytest.mark.parametrize("course_id", [None, "", 0, False, "missing"])
def test_deactivate_course_returns_false_for_missing_falsy_or_none_ids(course_id):
    courses = {"CS101": {"active": True}}

    result = deactivate_course(courses, course_id)

    assert result == (False, "Course not found")
    assert courses == {"CS101": {"active": True}}


def test_deactivate_course_supports_existing_falsy_ids():
    courses = {
        0: {"active": True},
        "": {"active": True},
        None: {"active": True},
    }

    for course_id in (0, "", None):
        result = deactivate_course(courses, course_id)

        assert result == (True, "Course deactivated")
        assert courses[course_id]["active"] is False


def test_deactivate_course_is_idempotent():
    courses = {
        "CS101": {"active": False},
    }

    result = deactivate_course(courses, "CS101")

    assert result == (True, "Course deactivated")
    assert courses["CS101"]["active"] is False


def test_deactivate_course_adds_active_flag_when_missing():
    courses = {
        "CS101": {"title": "Introduction to Computer Science"},
    }

    result = deactivate_course(courses, "CS101")

    assert result == (True, "Course deactivated")
    assert courses["CS101"] == {
        "title": "Introduction to Computer Science",
        "active": False,
    }


def test_deactivate_course_raises_type_error_for_unhashable_course_id():
    courses = {
        "CS101": {"active": True},
    }

    with pytest.raises(TypeError):
        deactivate_course(courses, ["CS101"])


def test_deactivate_course_raises_type_error_when_courses_is_none():
    with pytest.raises(TypeError):
        deactivate_course(None, "CS101")
