import pytest

from courses import has_time_conflict


def test_overlapping_single_slot_returns_true():
    schedule = {
        "CS101": {"Mon 09:00-10:00"},
        "CS102": {"Mon 09:00-10:00"},
    }
    assert has_time_conflict(schedule, "CS101", "CS102") is True


def test_overlapping_one_of_multiple_slots_returns_true():
    schedule = {
        "CS101": {"Mon 09:00-10:00", "Wed 14:00-15:00"},
        "CS102": {"Tue 11:00-12:00", "Wed 14:00-15:00"},
    }
    assert has_time_conflict(schedule, "CS101", "CS102") is True


def test_no_overlapping_slots_returns_false():
    schedule = {
        "CS101": {"Mon 09:00-10:00", "Wed 14:00-15:00"},
        "CS102": {"Tue 11:00-12:00", "Thu 16:00-17:00"},
    }
    assert has_time_conflict(schedule, "CS101", "CS102") is False


def test_same_day_but_non_overlapping_slots_returns_false():
    schedule = {
        "CS101": {"Mon 09:00-10:00"},
        "CS102": {"Mon 10:00-11:00"},
    }
    assert has_time_conflict(schedule, "CS101", "CS102") is False


def test_subset_of_slots_returns_true():
    schedule = {
        "CS101": {"Mon 09:00-10:00"},
        "CS102": {"Mon 09:00-10:00", "Tue 11:00-12:00"},
    }
    assert has_time_conflict(schedule, "CS101", "CS102") is True


def test_course_order_does_not_change_result():
    schedule = {
        "A": {"Mon 09:00-10:00"},
        "B": {"Mon 09:00-10:00", "Tue 11:00-12:00"},
    }
    assert has_time_conflict(schedule, "A", "B") is True
    assert has_time_conflict(schedule, "B", "A") is True


def test_same_course_with_slots_conflicts_with_itself():
    schedule = {"A": {"Mon 09:00-10:00"}}
    assert has_time_conflict(schedule, "A", "A") is True


def test_same_course_with_empty_slots_does_not_conflict_with_itself():
    schedule = {"A": set()}
    assert has_time_conflict(schedule, "A", "A") is False


def test_missing_first_course_returns_false():
    schedule = {"B": {"Mon 09:00-10:00"}}
    assert has_time_conflict(schedule, "A", "B") is False


def test_missing_second_course_returns_false():
    schedule = {"A": {"Mon 09:00-10:00"}}
    assert has_time_conflict(schedule, "A", "B") is False


def test_both_courses_missing_returns_false():
    schedule = {"C": {"Mon 09:00-10:00"}}
    assert has_time_conflict(schedule, "A", "B") is False


def test_empty_schedule_returns_false():
    assert has_time_conflict({}, "A", "B") is False


def test_empty_slot_set_returns_false():
    schedule = {
        "A": set(),
        "B": {"Mon 09:00-10:00"},
    }
    assert has_time_conflict(schedule, "A", "B") is False


def test_none_schedule_raises_attribute_error():
    with pytest.raises(AttributeError):
        has_time_conflict(None, "A", "B")


def test_non_mapping_schedule_raises_attribute_error():
    with pytest.raises(AttributeError):
        has_time_conflict([], "A", "B")


def test_unhashable_course_id_raises_type_error():
    schedule = {"A": {"Mon 09:00-10:00"}}
    with pytest.raises(TypeError):
        has_time_conflict(schedule, ["A"], "A")


def test_non_set_slot_values_raise_type_error():
    schedule = {
        "A": ["Mon 09:00-10:00"],
        "B": ["Mon 09:00-10:00"],
    }
    with pytest.raises(TypeError):
        has_time_conflict(schedule, "A", "B")
