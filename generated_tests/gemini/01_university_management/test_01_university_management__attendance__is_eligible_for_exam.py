from unittest.mock import MagicMock
import pytest
from attendance import is_eligible_for_exam


def test_eligible_when_above_default_threshold(monkeypatch):
    monkeypatch.setattr(
        "attendance.calculate_attendance_percentage",
        lambda records, student_id, course_id: 85.0,
    )
    assert is_eligible_for_exam([], "S101", "CS101") is True


def test_not_eligible_when_below_default_threshold(monkeypatch):
    monkeypatch.setattr(
        "attendance.calculate_attendance_percentage",
        lambda records, student_id, course_id: 70.0,
    )
    assert is_eligible_for_exam([], "S101", "CS101") is False


def test_eligible_when_exact_default_threshold(monkeypatch):
    monkeypatch.setattr(
        "attendance.calculate_attendance_percentage",
        lambda records, student_id, course_id: 75.0,
    )
    assert is_eligible_for_exam([], "S101", "CS101") is True


def test_eligible_with_custom_threshold(monkeypatch):
    monkeypatch.setattr(
        "attendance.calculate_attendance_percentage",
        lambda records, student_id, course_id: 65.0,
    )
    assert is_eligible_for_exam([], "S101", "CS101", min_percent=60) is True


def test_not_eligible_with_custom_threshold(monkeypatch):
    monkeypatch.setattr(
        "attendance.calculate_attendance_percentage",
        lambda records, student_id, course_id: 65.0,
    )
    assert is_eligible_for_exam([], "S101", "CS101", min_percent=70) is False


def test_boundary_just_below_threshold(monkeypatch):
    monkeypatch.setattr(
        "attendance.calculate_attendance_percentage",
        lambda records, student_id, course_id: 74.999,
    )
    assert is_eligible_for_exam([], "S101", "CS101", min_percent=75) is False


def test_boundary_just_above_threshold(monkeypatch):
    monkeypatch.setattr(
        "attendance.calculate_attendance_percentage",
        lambda records, student_id, course_id: 75.001,
    )
    assert is_eligible_for_exam([], "S101", "CS101", min_percent=75) is True


def test_zero_attendance_zero_threshold(monkeypatch):
    monkeypatch.setattr(
        "attendance.calculate_attendance_percentage",
        lambda records, student_id, course_id: 0,
    )
    assert is_eligible_for_exam([], "S101", "CS101", min_percent=0) is True


def test_perfect_attendance_full_threshold(monkeypatch):
    monkeypatch.setattr(
        "attendance.calculate_attendance_percentage",
        lambda records, student_id, course_id: 100,
    )
    assert is_eligible_for_exam([], "S101", "CS101", min_percent=100) is True


def test_argument_propagation(monkeypatch):
    mock_calc = MagicMock(return_value=80.0)
    monkeypatch.setattr("attendance.calculate_attendance_percentage", mock_calc)

    records = [{"date": "2023-01-01", "status": "present"}]
    student_id = "STU_42"
    course_id = "MATH_201"

    result = is_eligible_for_exam(records, student_id, course_id)

    mock_calc.assert_called_once_with(records, student_id, course_id)
    assert result is True


def test_propagates_calculator_exception(monkeypatch):
    def mock_calc(records, student_id, course_id):
        raise ValueError("Invalid student ID")

    monkeypatch.setattr("attendance.calculate_attendance_percentage", mock_calc)

    with pytest.raises(ValueError, match="Invalid student ID"):
        is_eligible_for_exam([], "invalid_id", "CS101")


def test_type_error_when_min_percent_incompatible(monkeypatch):
    monkeypatch.setattr(
        "attendance.calculate_attendance_percentage",
        lambda records, student_id, course_id: 75,
    )

    with pytest.raises(TypeError):
        is_eligible_for_exam([], "S101", "CS101", min_percent="75")


def test_type_error_when_calculated_percentage_is_none(monkeypatch):
    monkeypatch.setattr(
        "attendance.calculate_attendance_percentage",
        lambda records, student_id, course_id: None,
    )

    with pytest.raises(TypeError):
        is_eligible_for_exam([], "S101", "CS101")
