import pytest

from attendance import has_consecutive_absences


def recs(mapping):
    return {"S": {"C": mapping}}


def test_three_consecutive_absences():
    r = recs({"2024-01-01": "absent", "2024-01-02": "absent", "2024-01-03": "absent"})
    assert has_consecutive_absences(r, "S", "C") is True


def test_two_consecutive_below_default_threshold():
    r = recs({"2024-01-01": "absent", "2024-01-02": "absent", "2024-01-03": "present"})
    assert has_consecutive_absences(r, "S", "C") is False


def test_interrupted_by_present():
    r = recs({
        "2024-01-01": "absent",
        "2024-01-02": "absent",
        "2024-01-03": "present",
        "2024-01-04": "absent",
        "2024-01-05": "absent",
    })
    assert has_consecutive_absences(r, "S", "C") is False


def test_late_breaks_streak():
    r = recs({"2024-01-01": "absent", "2024-01-02": "late", "2024-01-03": "absent", "2024-01-04": "absent"})
    assert has_consecutive_absences(r, "S", "C") is False


def test_dates_sorted_before_checking():
    r = recs({"2024-01-03": "absent", "2024-01-01": "absent", "2024-01-04": "present", "2024-01-02": "absent"})
    assert has_consecutive_absences(r, "S", "C") is True


def test_unsorted_insert_order_with_gap():
    r = recs({"2024-01-01": "absent", "2024-01-03": "absent", "2024-01-02": "present", "2024-01-04": "absent"})
    assert has_consecutive_absences(r, "S", "C") is False


def test_custom_threshold_two():
    r = recs({"d1": "absent", "d2": "absent"})
    assert has_consecutive_absences(r, "S", "C", threshold=2) is True


def test_threshold_one():
    r = recs({"d1": "present", "d2": "absent"})
    assert has_consecutive_absences(r, "S", "C", threshold=1) is True


def test_threshold_larger_than_records():
    r = recs({"d1": "absent", "d2": "absent"})
    assert has_consecutive_absences(r, "S", "C", threshold=5) is False


def test_threshold_zero_with_no_absences():
    r = recs({"d1": "present"})
    assert has_consecutive_absences(r, "S", "C", threshold=0) is False


def test_empty_course():
    assert has_consecutive_absences(recs({}), "S", "C") is False


def test_unknown_student():
    assert has_consecutive_absences(recs({"d": "absent"}), "X", "C") is False


def test_unknown_course():
    assert has_consecutive_absences(recs({"d": "absent"}), "S", "X") is False


def test_empty_records():
    assert has_consecutive_absences({}, "S", "C") is False


def test_more_than_threshold():
    r = recs({f"d{i}": "absent" for i in range(5)})
    assert has_consecutive_absences(r, "S", "C") is True


def test_none_records_raises():
    with pytest.raises(TypeError):
        has_consecutive_absences(None, "S", "C")


def test_mixed_key_types_raise():
    r = recs({1: "absent", "a": "absent"})
    with pytest.raises(TypeError):
        has_consecutive_absences(r, "S", "C")
