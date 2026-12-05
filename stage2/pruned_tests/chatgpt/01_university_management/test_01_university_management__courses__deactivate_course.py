from courses import deactivate_course


def test_deactivates_active_course():
    courses = {"CS101": {"active": True, "credits": 3}}
    assert deactivate_course(courses, "CS101") == (True, "Course deactivated")
    assert courses["CS101"]["active"] is False


def test_deactivates_course_even_when_already_inactive():
    courses = {"CS101": {"active": False}}
    assert deactivate_course(courses, "CS101") == (True, "Course deactivated")
    assert courses["CS101"]["active"] is False


def test_missing_course_returns_not_found():
    assert deactivate_course({}, "CS101") == (False, "Course not found")


def test_missing_course_does_not_change_other_courses():
    courses = {"MATH201": {"active": True}}
    before = {key: value.copy() for key, value in courses.items()}
    assert deactivate_course(courses, "CS101") == (False, "Course not found")
    assert courses == before


def test_deactivation_preserves_other_course_fields():
    courses = {"CS101": {"active": True, "name": "Intro to CS", "credits": 4}}
    assert deactivate_course(courses, "CS101")[0] is True
    assert courses["CS101"] == {"active": False, "name": "Intro to CS", "credits": 4}


def test_adds_active_field_when_missing():
    courses = {"CS101": {"name": "Intro to CS"}}
    assert deactivate_course(courses, "CS101") == (True, "Course deactivated")
    assert courses["CS101"]["active"] is False


def test_supports_integer_course_ids():
    courses = {101: {"active": True}}
    assert deactivate_course(courses, 101) == (True, "Course deactivated")
    assert courses[101]["active"] is False


def test_none_id_is_not_found_when_absent():
    courses = {"CS101": {"active": True}}
    assert deactivate_course(courses, None) == (False, "Course not found")


def test_none_id_can_match_existing_key():
    courses = {None: {"active": True}}
    assert deactivate_course(courses, None) == (True, "Course deactivated")
    assert courses[None]["active"] is False


def test_only_selected_course_is_deactivated():
    courses = {"CS101": {"active": True}, "MATH201": {"active": True}}
    assert deactivate_course(courses, "CS101")[0] is True
    assert courses["CS101"]["active"] is False
    assert courses["MATH201"]["active"] is True
