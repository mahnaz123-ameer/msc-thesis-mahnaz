import pytest
from courses import get_courses_with_seats


def make_course(active=True, enrolled=None, max_students=3):
    return {"active": active, "enrolled": list(enrolled or []), "max_students": max_students}


def test_returns_course_with_free_seats():
    courses = {"CS101": make_course(enrolled=["S1"], max_students=3)}
    result = get_courses_with_seats(courses)
    assert result == courses


def test_excludes_full_course():
    courses = {"CS101": make_course(enrolled=["S1", "S2"], max_students=2)}
    assert get_courses_with_seats(courses) == {}


def test_excludes_inactive_course():
    courses = {"CS101": make_course(active=False, enrolled=[], max_students=5)}
    assert get_courses_with_seats(courses) == {}


def test_mixed_courses_filtered_correctly():
    courses = {
        "A": make_course(enrolled=[], max_students=1),
        "B": make_course(enrolled=["S1"], max_students=1),
        "C": make_course(active=False, enrolled=[], max_students=10),
        "D": make_course(enrolled=["S1", "S2"], max_students=5),
    }
    result = get_courses_with_seats(courses)
    assert set(result.keys()) == {"A", "D"}


def test_empty_courses_returns_empty_dict():
    assert get_courses_with_seats({}) == {}


def test_zero_capacity_course_excluded():
    courses = {"X": make_course(enrolled=[], max_students=0)}
    assert get_courses_with_seats(courses) == {}


def test_overfull_course_excluded():
    courses = {"X": make_course(enrolled=["S1", "S2", "S3"], max_students=2)}
    assert get_courses_with_seats(courses) == {}


def test_one_seat_left_included():
    courses = {"X": make_course(enrolled=["S1", "S2"], max_students=3)}
    assert "X" in get_courses_with_seats(courses)


def test_returned_info_is_same_object():
    info = make_course(enrolled=[], max_students=2)
    courses = {"X": info}
    result = get_courses_with_seats(courses)
    assert result["X"] is info


def test_does_not_modify_input():
    courses = {
        "A": make_course(enrolled=[], max_students=1),
        "B": make_course(active=False),
    }
    snapshot = {k: dict(v, enrolled=list(v["enrolled"])) for k, v in courses.items()}
    get_courses_with_seats(courses)
    assert courses == snapshot


def test_returns_new_dict():
    courses = {"A": make_course()}
    result = get_courses_with_seats(courses)
    assert result is not courses


def test_truthy_active_value_accepted():
    courses = {"A": {"active": 1, "enrolled": [], "max_students": 2}}
    assert "A" in get_courses_with_seats(courses)


def test_missing_active_key_raises_keyerror():
    courses = {"A": {"enrolled": [], "max_students": 2}}
    with pytest.raises(KeyError):
        get_courses_with_seats(courses)


def test_missing_enrolled_key_raises_keyerror():
    courses = {"A": {"active": True, "max_students": 2}}
    with pytest.raises(KeyError):
        get_courses_with_seats(courses)


def test_missing_max_students_key_raises_keyerror():
    courses = {"A": {"active": True, "enrolled": []}}
    with pytest.raises(KeyError):
        get_courses_with_seats(courses)


def test_none_input_raises_attribute_error():
    with pytest.raises(AttributeError):
        get_courses_with_seats(None)


def test_list_input_raises_attribute_error():
    with pytest.raises(AttributeError):
        get_courses_with_seats([("A", make_course())])


def test_non_numeric_max_students_raises_type_error():
    courses = {"A": {"active": True, "enrolled": [], "max_students": "five"}}
    with pytest.raises(TypeError):
        get_courses_with_seats(courses)
