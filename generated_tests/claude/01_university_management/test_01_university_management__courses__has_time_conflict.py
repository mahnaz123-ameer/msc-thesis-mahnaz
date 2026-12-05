import pytest
from courses import has_time_conflict


@pytest.fixture
def schedule():
    return {
        "CS101": {"MON-09", "WED-09"},
        "MA101": {"MON-09", "FRI-11"},
        "PH101": {"TUE-10", "THU-10"},
        "EN101": set(),
    }


def test_overlapping_courses_conflict(schedule):
    assert has_time_conflict(schedule, "CS101", "MA101") is True


def test_non_overlapping_courses_no_conflict(schedule):
    assert has_time_conflict(schedule, "CS101", "PH101") is False


def test_conflict_is_symmetric(schedule):
    assert has_time_conflict(schedule, "MA101", "CS101") == has_time_conflict(schedule, "CS101", "MA101")


def test_same_course_with_slots_conflicts_with_itself(schedule):
    assert has_time_conflict(schedule, "CS101", "CS101") is True


def test_course_with_no_slots_never_conflicts(schedule):
    assert has_time_conflict(schedule, "EN101", "CS101") is False
    assert has_time_conflict(schedule, "EN101", "EN101") is False


def test_identical_slot_sets_conflict():
    schedule = {"A": {"MON-09"}, "B": {"MON-09"}}
    assert has_time_conflict(schedule, "A", "B") is True


def test_unknown_first_course_no_conflict(schedule):
    assert has_time_conflict(schedule, "XX999", "CS101") is False


def test_unknown_second_course_no_conflict(schedule):
    assert has_time_conflict(schedule, "CS101", "XX999") is False


def test_both_unknown_courses_no_conflict(schedule):
    assert has_time_conflict(schedule, "X1", "X2") is False


def test_empty_schedule_no_conflict():
    assert has_time_conflict({}, "CS101", "MA101") is False


def test_returns_bool_type(schedule):
    assert isinstance(has_time_conflict(schedule, "CS101", "MA101"), bool)
    assert isinstance(has_time_conflict(schedule, "CS101", "PH101"), bool)


def test_does_not_modify_schedule(schedule):
    has_time_conflict(schedule, "CS101", "MA101")
    assert schedule["CS101"] == {"MON-09", "WED-09"}
    assert schedule["MA101"] == {"MON-09", "FRI-11"}


def test_list_slots_raise_type_error():
    schedule = {"A": ["MON-09"], "B": ["MON-09"]}
    with pytest.raises(TypeError):
        has_time_conflict(schedule, "A", "B")


def test_none_schedule_raises():
    with pytest.raises(AttributeError):
        has_time_conflict(None, "A", "B")
