import pytest
from courses import has_time_conflict


def test_has_time_conflict_with_single_overlap():
    schedule = {
        "CS101": {"Mon 9:00", "Wed 9:00"},
        "MATH201": {"Wed 9:00", "Fri 9:00"},
    }
    assert has_time_conflict(schedule, "CS101", "MATH201") is True
    assert has_time_conflict(schedule, "MATH201", "CS101") is True


def test_has_time_conflict_with_multiple_overlaps():
    schedule = {
        "CS101": {"Mon 9:00", "Wed 9:00", "Fri 9:00"},
        "CS102": {"Mon 9:00", "Wed 9:00", "Fri 11:00"},
    }
    assert has_time_conflict(schedule, "CS101", "CS102") is True


def test_has_time_conflict_no_overlap():
    schedule = {
        "CS101": {"Mon 9:00", "Wed 9:00"},
        "HIST101": {"Tue 10:00", "Thu 10:00"},
    }
    assert has_time_conflict(schedule, "CS101", "HIST101") is False
    assert has_time_conflict(schedule, "HIST101", "CS101") is False


def test_has_time_conflict_empty_schedule():
    schedule = {}
    assert has_time_conflict(schedule, "CS101", "MATH201") is False


def test_has_time_conflict_course_1_missing():
    schedule = {
        "MATH201": {"Mon 10:00"},
    }
    assert has_time_conflict(schedule, "CS101", "MATH201") is False


def test_has_time_conflict_course_2_missing():
    schedule = {
        "CS101": {"Mon 10:00"},
    }
    assert has_time_conflict(schedule, "CS101", "MATH201") is False


def test_has_time_conflict_both_courses_missing():
    schedule = {
        "PHYS101": {"Mon 10:00"},
    }
    assert has_time_conflict(schedule, "CS101", "MATH201") is False


def test_has_time_conflict_empty_slot_sets():
    schedule = {
        "CS101": set(),
        "MATH201": set(),
    }
    assert has_time_conflict(schedule, "CS101", "MATH201") is False


def test_has_time_conflict_same_course_with_slots():
    schedule = {
        "CS101": {"Mon 9:00"},
    }
    assert has_time_conflict(schedule, "CS101", "CS101") is True


def test_has_time_conflict_same_course_with_empty_slots():
    schedule = {
        "CS101": set(),
    }
    assert has_time_conflict(schedule, "CS101", "CS101") is False


def test_has_time_conflict_same_course_not_in_schedule():
    schedule = {}
    assert has_time_conflict(schedule, "CS101", "CS101") is False


def test_has_time_conflict_complex_slot_types():
    # Slots represented as tuples (e.g., (day, start_hour, end_hour))
    schedule = {
        "BIO101": {("Mon", 10, 12), ("Wed", 10, 12)},
        "CHEM101": {("Tue", 10, 12), ("Wed", 10, 12)},
    }
    assert has_time_conflict(schedule, "BIO101", "CHEM101") is True


def test_has_time_conflict_none_schedule():
    with pytest.raises(AttributeError):
        has_time_conflict(None, "CS101", "MATH201")


def test_has_time_conflict_invalid_slot_type_lists():
    # When courses contain lists instead of sets, bitwise & raises TypeError
    schedule = {
        "CS101": ["Mon 9:00"],
        "MATH201": ["Mon 9:00"],
    }
    with pytest.raises(TypeError):
        has_time_conflict(schedule, "CS101", "MATH201")
