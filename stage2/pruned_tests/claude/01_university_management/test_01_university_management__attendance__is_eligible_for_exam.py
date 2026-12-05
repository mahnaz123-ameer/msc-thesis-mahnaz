import pytest
from unittest.mock import patch

import attendance
from attendance import is_eligible_for_exam


def _with_pct(pct):
    return patch.object(attendance, "calculate_attendance_percentage", return_value=pct)


def test_above_default_minimum_is_eligible():
    with _with_pct(90):
        assert is_eligible_for_exam([], "S1", "C1") is True


def test_below_default_minimum_is_not_eligible():
    with _with_pct(60):
        assert is_eligible_for_exam([], "S1", "C1") is False


def test_exactly_default_minimum_is_eligible():
    with _with_pct(75):
        assert is_eligible_for_exam([], "S1", "C1") is True


def test_just_below_default_minimum_is_not_eligible():
    with _with_pct(74.99):
        assert is_eligible_for_exam([], "S1", "C1") is False


def test_full_attendance_is_eligible():
    with _with_pct(100):
        assert is_eligible_for_exam([], "S1", "C1") is True


def test_zero_attendance_is_not_eligible():
    with _with_pct(0):
        assert is_eligible_for_exam([], "S1", "C1") is False


def test_custom_minimum_higher():
    with _with_pct(80):
        assert is_eligible_for_exam([], "S1", "C1", min_percent=85) is False


def test_custom_minimum_lower():
    with _with_pct(50):
        assert is_eligible_for_exam([], "S1", "C1", min_percent=40) is True


def test_custom_minimum_exact_boundary():
    with _with_pct(60):
        assert is_eligible_for_exam([], "S1", "C1", min_percent=60) is True


def test_zero_minimum_always_eligible():
    with _with_pct(0):
        assert is_eligible_for_exam([], "S1", "C1", min_percent=0) is True


def test_minimum_above_100_never_eligible():
    with _with_pct(100):
        assert is_eligible_for_exam([], "S1", "C1", min_percent=101) is False


def test_arguments_passed_to_percentage_helper():
    records = [{"student_id": "S1", "course_id": "C1", "present": True}]
    with _with_pct(90) as mocked:
        is_eligible_for_exam(records, "S1", "C1")
    mocked.assert_called_once_with(records, "S1", "C1")


def test_returns_bool():
    with _with_pct(80):
        assert isinstance(is_eligible_for_exam([], "S1", "C1"), bool)


def test_none_percentage_raises_type_error():
    with _with_pct(None):
        with pytest.raises(TypeError):
            is_eligible_for_exam([], "S1", "C1")


def test_non_numeric_minimum_raises_type_error():
    with _with_pct(80):
        with pytest.raises(TypeError):
            is_eligible_for_exam([], "S1", "C1", min_percent="75")


def test_empty_records_without_mock_does_not_make_student_eligible():
    # With no attendance records at all a student should not be eligible
    # (or the helper may raise); both are acceptable behaviours.
    try:
        result = is_eligible_for_exam([], "S1", "C1")
    except Exception:
        return
    assert result is False
