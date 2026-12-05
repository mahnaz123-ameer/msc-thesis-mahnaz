import pytest

from attendance import get_absent_students_on_date


def make_records():
    return {
        "S1": {"CS101": {"2024-01-01": "absent", "2024-01-02": "present"}},
        "S2": {"CS101": {"2024-01-01": "present"}},
        "S3": {"CS101": {"2024-01-01": "absent"}, "MA101": {"2024-01-01": "absent"}},
        "S4": {"MA101": {"2024-01-01": "absent"}},
        "S5": {"CS101": {"2024-01-01": "late"}},
    }


def test_returns_absent_students():
    assert get_absent_students_on_date(make_records(), "CS101", "2024-01-01") == ["S1", "S3"]


def test_other_course():
    assert get_absent_students_on_date(make_records(), "MA101", "2024-01-01") == ["S3", "S4"]


def test_no_absences_on_date():
    assert get_absent_students_on_date(make_records(), "CS101", "2024-01-02") == []


def test_date_not_recorded():
    assert get_absent_students_on_date(make_records(), "CS101", "2030-01-01") == []


def test_unknown_course():
    assert get_absent_students_on_date(make_records(), "XX", "2024-01-01") == []


def test_empty_records():
    assert get_absent_students_on_date({}, "CS101", "2024-01-01") == []


def test_late_not_counted():
    result = get_absent_students_on_date(make_records(), "CS101", "2024-01-01")
    assert "S5" not in result


def test_student_without_courses():
    records = {"S1": {}}
    assert get_absent_students_on_date(records, "CS101", "2024-01-01") == []


def test_returns_list():
    assert isinstance(get_absent_students_on_date(make_records(), "CS101", "2024-01-01"), list)


def test_none_records_raises():
    with pytest.raises(AttributeError):
        get_absent_students_on_date(None, "CS101", "2024-01-01")


def test_course_value_not_dict_raises():
    with pytest.raises(AttributeError):
        get_absent_students_on_date({"S": {"C": ["absent"]}}, "C", "d")
