import pytest

from examination import get_exam_lowest


def test_returns_lowest_when_multiple_results():
    exams = {"E1": {"alice": 80, "bob": 70, "carol": 90}}
    assert get_exam_lowest(exams, "E1") == 70


def test_returns_single_value():
    exams = {"E1": {"alice": 95}}
    assert get_exam_lowest(exams, "E1") == 95


def test_returns_none_when_no_results():
    exams = {"E1": {}}
    assert get_exam_lowest(exams, "E1") is None


def test_returns_none_when_exam_not_found():
    exams = {"E1": {"alice": 80}}
    assert get_exam_lowest(exams, "E2") is None


def test_returns_none_when_exams_empty():
    exams = {}
    assert get_exam_lowest(exams, "E1") is None


def test_all_equal_values():
    exams = {"E1": {"alice": 75, "bob": 75, "carol": 75}}
    assert get_exam_lowest(exams, "E1") == 75


def test_includes_negative_and_zero_values():
    exams = {"E1": {"alice": 0, "bob": -5, "carol": 3}}
    assert get_exam_lowest(exams, "E1") == -5


def test_floating_point_results():
    exams = {"E1": {"alice": 88.5, "bob": 72.25, "carol": 91.0}}
    assert get_exam_lowest(exams, "E1") == 72.25


def test_invalid_input_exams_none_returns_none_or_raises():
    try:
        result = get_exam_lowest(None, "E1")
    except Exception:
        assert True
    else:
        assert result is None


def test_invalid_input_exam_id_none_returns_none_or_raises():
    exams = {"E1": {"alice": 80}}
    try:
        result = get_exam_lowest(exams, None)
    except Exception:
        assert True
    else:
        assert result is None
