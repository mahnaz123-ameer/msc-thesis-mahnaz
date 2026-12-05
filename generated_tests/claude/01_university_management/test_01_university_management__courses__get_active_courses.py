import pytest

from courses import get_active_courses


def make_courses():
    return {
        "CS101": {"name": "CS", "active": True},
        "MA101": {"name": "Math", "active": False},
        "PH101": {"name": "Physics", "active": True},
    }


def test_filters_active():
    result = get_active_courses(make_courses())
    assert set(result) == {"CS101", "PH101"}


def test_values_preserved():
    courses = make_courses()
    result = get_active_courses(courses)
    assert result["CS101"] is courses["CS101"]


def test_all_inactive():
    courses = {"A": {"active": False}, "B": {"active": False}}
    assert get_active_courses(courses) == {}


def test_all_active():
    courses = {"A": {"active": True}, "B": {"active": True}}
    assert get_active_courses(courses) == courses


def test_empty():
    assert get_active_courses({}) == {}


def test_returns_new_dict():
    courses = {"A": {"active": True}}
    result = get_active_courses(courses)
    assert result is not courses
    result["B"] = {}
    assert "B" not in courses


def test_does_not_mutate_input():
    courses = make_courses()
    get_active_courses(courses)
    assert len(courses) == 3


def test_truthy_values():
    courses = {"A": {"active": 1}, "B": {"active": 0}, "C": {"active": "yes"}, "D": {"active": ""}}
    assert set(get_active_courses(courses)) == {"A", "C"}


def test_none_active_excluded():
    assert get_active_courses({"A": {"active": None}}) == {}


def test_missing_active_key_raises():
    with pytest.raises(KeyError):
        get_active_courses({"A": {"name": "x"}})


def test_none_input_raises():
    with pytest.raises(AttributeError):
        get_active_courses(None)


def test_list_input_raises():
    with pytest.raises(AttributeError):
        get_active_courses([("A", {"active": True})])
