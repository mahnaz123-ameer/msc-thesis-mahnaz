import pytest
from attendance import has_consecutive_absences


def test_student_not_in_records():
    records = {
        "s2": {
            "c1": {"2023-10-01": "absent"}
        }
    }
    assert has_consecutive_absences(records, "s1", "c1", threshold=3) is False


def test_course_not_in_records():
    records = {
        "s1": {
            "c2": {"2023-10-01": "absent"}
        }
    }
    assert has_consecutive_absences(records, "s1", "c1", threshold=3) is False


def test_no_absences():
    records = {
        "s1": {
            "c1": {
                "2023-10-01": "present",
                "2023-10-02": "present",
                "2023-10-03": "present",
            }
        }
    }
    assert has_consecutive_absences(records, "s1", "c1", threshold=3) is False


def test_below_threshold():
    records = {
        "s1": {
            "c1": {
                "2023-10-01": "present",
                "2023-10-02": "absent",
                "2023-10-03": "absent",
                "2023-10-04": "present",
            }
        }
    }
    assert has_consecutive_absences(records, "s1", "c1", threshold=3) is False


def test_exact_threshold():
    records = {
        "s1": {
            "c1": {
                "2023-10-01": "present",
                "2023-10-02": "absent",
                "2023-10-03": "absent",
                "2023-10-04": "absent",
                "2023-10-05": "present",
            }
        }
    }
    assert has_consecutive_absences(records, "s1", "c1", threshold=3) is True


def test_above_threshold():
    records = {
        "s1": {
            "c1": {
                "2023-10-01": "absent",
                "2023-10-02": "absent",
                "2023-10-03": "absent",
                "2023-10-04": "absent",
            }
        }
    }
    assert has_consecutive_absences(records, "s1", "c1", threshold=3) is True


def test_reset_consecutive_absences():
    records = {
        "s1": {
            "c1": {
                "2023-10-01": "absent",
                "2023-10-02": "absent",
                "2023-10-03": "present",
                "2023-10-04": "absent",
                "2023-10-05": "absent",
            }
        }
    }
    assert has_consecutive_absences(records, "s1", "c1", threshold=3) is False


def test_custom_threshold():
    records = {
        "s1": {
            "c1": {
                "2023-10-01": "absent",
                "2023-10-02": "absent",
            }
        }
    }
    assert has_consecutive_absences(records, "s1", "c1", threshold=2) is True
    assert has_consecutive_absences(records, "s1", "c1", threshold=3) is False


def test_unsorted_dates():
    # The function should internally sort dates correctly
    records = {
        "s1": {
            "c1": {
                "2023-10-03": "absent",
                "2023-10-01": "absent",
                "2023-10-02": "absent",
            }
        }
    }
    assert has_consecutive_absences(records, "s1", "c1", threshold=3) is True


def test_empty_records_for_course():
    records = {
        "s1": {
            "c1": {}
        }
    }
    assert has_consecutive_absences(records, "s1", "c1", threshold=3) is False
