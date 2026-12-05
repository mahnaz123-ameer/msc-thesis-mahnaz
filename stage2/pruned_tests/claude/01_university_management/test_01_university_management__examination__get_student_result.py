import pytest
from examination import get_student_result


@pytest.fixture
def exams():
    return {
        "E1": {"results": {"S1": 80, "S2": 0}},
        "E2": {"results": {}},
    }


def test_returns_student_marks(exams):
    assert get_student_result(exams, "E1", "S1") == 80


def test_zero_marks_returned_not_none(exams):
    result = get_student_result(exams, "E1", "S2")
    assert result == 0
    assert result is not None


def test_student_not_in_results_returns_none(exams):
    assert get_student_result(exams, "E1", "S99") is None


def test_exam_with_no_results_returns_none(exams):
    assert get_student_result(exams, "E2", "S1") is None


def test_unknown_exam_returns_none(exams):
    assert get_student_result(exams, "E999", "S1") is None


def test_empty_exams_returns_none():
    assert get_student_result({}, "E1", "S1") is None


def test_none_student_id_returns_none(exams):
    assert get_student_result(exams, "E1", None) is None


def test_float_marks():
    exams = {"E": {"results": {"S1": 72.5}}}
    assert get_student_result(exams, "E", "S1") == 72.5


def test_missing_results_key_raises():
    with pytest.raises(KeyError):
        get_student_result({"E1": {}}, "E1", "S1")


def test_none_exams_raises():
    with pytest.raises(TypeError):
        get_student_result(None, "E1", "S1")
