import pytest

from attendance import calculate_shortage


def recs(statuses):
    return {"S": {"C": {f"d{i}": s for i, s in enumerate(statuses)}}}


def test_no_shortage_when_fully_present():
    assert calculate_shortage(recs(["present"] * 4), "S", "C") == 0


def test_shortage_basic():
    # 4 classes, 75% -> 3 required, 1 present -> shortage 2
    assert calculate_shortage(recs(["present", "absent", "absent", "absent"]), "S", "C") == 2


def test_exactly_at_threshold():
    assert calculate_shortage(recs(["present", "present", "late", "absent"]), "S", "C") == 0


def test_late_counts_as_present():
    assert calculate_shortage(recs(["late", "late", "late", "late"]), "S", "C") == 0


def test_all_absent():
    assert calculate_shortage(recs(["absent"] * 10), "S", "C") == 8  # 7.5 -> round -> 8


def test_custom_min_percent():
    assert calculate_shortage(recs(["absent"] * 10), "S", "C", min_percent=50) == 5


def test_min_percent_zero():
    assert calculate_shortage(recs(["absent"] * 5), "S", "C", min_percent=0) == 0


def test_min_percent_hundred():
    assert calculate_shortage(recs(["present", "absent", "absent"]), "S", "C", min_percent=100) == 2


def test_never_negative():
    assert calculate_shortage(recs(["present"] * 10), "S", "C", min_percent=10) == 0


def test_rounding_bankers():
    # 6 classes * 0.75 = 4.5 required, 0 present -> round(4.5) == 4
    assert calculate_shortage(recs(["absent"] * 6), "S", "C") == 4


def test_unknown_student():
    assert calculate_shortage(recs(["absent"]), "X", "C") == 0


def test_unknown_course():
    assert calculate_shortage(recs(["absent"]), "S", "X") == 0


def test_empty_records():
    assert calculate_shortage({}, "S", "C") == 0


def test_empty_course():
    assert calculate_shortage({"S": {"C": {}}}, "S", "C") == 0


def test_returns_int():
    assert isinstance(calculate_shortage(recs(["absent"] * 4), "S", "C"), int)


def test_invalid_min_percent_type():
    with pytest.raises(TypeError):
        calculate_shortage(recs(["absent"]), "S", "C", min_percent="75")


def test_none_records_raises():
    with pytest.raises(TypeError):
        calculate_shortage(None, "S", "C")
