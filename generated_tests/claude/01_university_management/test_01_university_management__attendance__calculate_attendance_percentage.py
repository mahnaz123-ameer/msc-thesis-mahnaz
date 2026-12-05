import pytest

from attendance import calculate_attendance_percentage


def make_records():
    return {
        "S1": {
            "CS101": {
                "2024-01-01": "present",
                "2024-01-02": "absent",
                "2024-01-03": "late",
                "2024-01-04": "present",
            },
            "MA101": {},
        },
        "S2": {"CS101": {"2024-01-01": "absent", "2024-01-02": "absent"}},
    }


def test_mixed_statuses():
    assert calculate_attendance_percentage(make_records(), "S1", "CS101") == 75.0


def test_all_absent():
    assert calculate_attendance_percentage(make_records(), "S2", "CS101") == 0.0


def test_all_present():
    records = {"S": {"C": {"d1": "present", "d2": "present"}}}
    assert calculate_attendance_percentage(records, "S", "C") == 100.0


def test_late_counts_as_present():
    records = {"S": {"C": {"d1": "late", "d2": "late"}}}
    assert calculate_attendance_percentage(records, "S", "C") == 100.0


def test_rounding_to_two_decimals():
    records = {"S": {"C": {"d1": "present", "d2": "absent", "d3": "absent"}}}
    assert calculate_attendance_percentage(records, "S", "C") == 33.33


def test_rounding_two_thirds():
    records = {"S": {"C": {"d1": "present", "d2": "present", "d3": "absent"}}}
    assert calculate_attendance_percentage(records, "S", "C") == 66.67


def test_unknown_student():
    assert calculate_attendance_percentage(make_records(), "S99", "CS101") == 0.0


def test_unknown_course():
    assert calculate_attendance_percentage(make_records(), "S1", "XX999") == 0.0


def test_empty_course_records():
    assert calculate_attendance_percentage(make_records(), "S1", "MA101") == 0.0


def test_empty_records():
    assert calculate_attendance_percentage({}, "S1", "CS101") == 0.0


def test_unknown_status_not_counted():
    records = {"S": {"C": {"d1": "excused", "d2": "present"}}}
    assert calculate_attendance_percentage(records, "S", "C") == 50.0


def test_status_case_sensitive():
    records = {"S": {"C": {"d1": "Present"}}}
    assert calculate_attendance_percentage(records, "S", "C") == 0.0


def test_returns_float():
    result = calculate_attendance_percentage(make_records(), "S1", "CS101")
    assert isinstance(result, float)


def test_does_not_mutate_records():
    records = make_records()
    snapshot = {k: {c: dict(d) for c, d in v.items()} for k, v in records.items()}
    calculate_attendance_percentage(records, "S1", "CS101")
    assert records == snapshot


def test_none_records_raises():
    with pytest.raises(TypeError):
        calculate_attendance_percentage(None, "S1", "CS101")


def test_course_value_not_dict_raises():
    records = {"S": {"C": ["present"]}}
    with pytest.raises(AttributeError):
        calculate_attendance_percentage(records, "S", "C")
