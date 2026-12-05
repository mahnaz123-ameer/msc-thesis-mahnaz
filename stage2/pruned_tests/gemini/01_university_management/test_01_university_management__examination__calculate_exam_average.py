import pytest
from examination import calculate_exam_average


def test_calculate_exam_average_empty_results(monkeypatch):
    """Test when get_exam_results returns an empty dictionary."""
    monkeypatch.setattr("examination.get_exam_results", lambda exams, eid: {})
    assert calculate_exam_average({}, "EXAM001") == 0.0


def test_calculate_exam_average_none_results(monkeypatch):
    """Test when get_exam_results returns None."""
    monkeypatch.setattr("examination.get_exam_results", lambda exams, eid: None)
    assert calculate_exam_average({}, "EXAM001") == 0.0


def test_calculate_exam_average_single_student(monkeypatch):
    """Test average with a single student's mark."""
    monkeypatch.setattr(
        "examination.get_exam_results",
        lambda exams, eid: {"student_1": 85.0},
    )
    result = calculate_exam_average({}, "EXAM001")
    assert result == 85.0
    assert isinstance(result, float)


def test_calculate_exam_average_multiple_students_exact(monkeypatch):
    """Test average calculation with multiple marks that yield an exact average."""
    monkeypatch.setattr(
        "examination.get_exam_results",
        lambda exams, eid: {"s1": 80, "s2": 90, "s3": 100},
    )
    assert calculate_exam_average({}, "EXAM001") == 90.0


def test_calculate_exam_average_rounding(monkeypatch):
    """Test that the average is rounded to 2 decimal places."""
    # (10 + 10 + 11) / 3 = 31 / 3 = 10.3333... -> 10.33
    monkeypatch.setattr(
        "examination.get_exam_results",
        lambda exams, eid: {"s1": 10, "s2": 10, "s3": 11},
    )
    assert calculate_exam_average({}, "EXAM001") == 10.33


def test_calculate_exam_average_float_rounding_half_up(monkeypatch):
    """Test average calculation with float values requiring rounding."""
    # (85.5 + 92.25) / 2 = 177.75 / 2 = 88.875 -> 88.88
    monkeypatch.setattr(
        "examination.get_exam_results",
        lambda exams, eid: {"s1": 85.5, "s2": 92.25},
    )
    assert calculate_exam_average({}, "EXAM001") == 88.88


def test_calculate_exam_average_all_zero_marks(monkeypatch):
    """Test when all students scored zero."""
    monkeypatch.setattr(
        "examination.get_exam_results",
        lambda exams, eid: {"s1": 0, "s2": 0.0},
    )
    assert calculate_exam_average({}, "EXAM001") == 0.0


def test_calculate_exam_average_passes_correct_arguments(monkeypatch):
    """Test that exams and exam_id arguments are correctly passed to get_exam_results."""
    captured_args = {}

    def mock_get_results(exams, exam_id):
        captured_args["exams"] = exams
        captured_args["exam_id"] = exam_id
        return {"s1": 75}

    monkeypatch.setattr("examination.get_exam_results", mock_get_results)
    exams_data = {"EXAM100": {"s1": 75}}
    calculate_exam_average(exams_data, "EXAM100")

    assert captured_args["exams"] == exams_data
    assert captured_args["exam_id"] == "EXAM100"


def test_calculate_exam_average_non_numeric_values_raises_type_error(monkeypatch):
    """Test that non-numeric marks in results trigger a TypeError."""
    monkeypatch.setattr(
        "examination.get_exam_results",
        lambda exams, eid: {"s1": "A", "s2": "B"},
    )
    with pytest.raises(TypeError):
        calculate_exam_average({}, "EXAM001")
