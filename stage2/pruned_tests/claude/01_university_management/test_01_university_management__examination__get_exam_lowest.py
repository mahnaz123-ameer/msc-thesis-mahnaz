import pytest
from examination import get_exam_lowest


@pytest.fixture
def exams():
    return {
        "E1": {"results": {"S1": 80, "S2": 95, "S3": 60}},
        "E2": {"results": {"S1": 42}},
        "E3": {"results": {}},
        "E4": {"results": {"S1": 30, "S2": 30, "S3": 90}},
        "E5": {"results": {"S1": 0, "S2": 50}},
    }


def test_lowest_of_several(exams):
    assert get_exam_lowest(exams, "E1") == 60


def test_single_result(exams):
    assert get_exam_lowest(exams, "E2") == 42


def test_tied_lowest(exams):
    assert get_exam_lowest(exams, "E4") == 30


def test_zero_lowest_returns_zero_not_none(exams):
    result = get_exam_lowest(exams, "E5")
    assert result == 0
    assert result is not None


def test_float_marks():
    exams = {"E": {"results": {"S1": 33.5, "S2": 33.25}}}
    assert get_exam_lowest(exams, "E") == 33.25


def test_no_results_returns_none(exams):
    assert get_exam_lowest(exams, "E3") is None


def test_unknown_exam_returns_none(exams):
    assert get_exam_lowest(exams, "E999") is None


def test_empty_exams_returns_none():
    assert get_exam_lowest({}, "E1") is None


def test_mixed_incomparable_marks_raise():
    exams = {"E": {"results": {"S1": 50, "S2": "A"}}}
    with pytest.raises(TypeError):
        get_exam_lowest(exams, "E")


def test_none_exams_raises():
    with pytest.raises(TypeError):
        get_exam_lowest(None, "E1")
