import pytest

from examination import calculate_exam_average

import examination


def _patch_get_exam_results(monkeypatch, results):
    def fake_get_exam_results(exams, exam_id):
        return results

    monkeypatch.setattr(examination, "get_exam_results", fake_get_exam_results)


def test_calculates_average_for_multiple_marks(monkeypatch):
    _patch_get_exam_results(monkeypatch, {"alice": 80, "bob": 90, "carol": 70})

    assert calculate_exam_average([], "math") == 80.0


def test_rounds_average_to_two_decimal_places(monkeypatch):
    _patch_get_exam_results(monkeypatch, {"a": 1, "b": 2, "c": 2})

    assert calculate_exam_average([], "math") == 1.67


def test_average_of_single_mark(monkeypatch):
    _patch_get_exam_results(monkeypatch, {"alice": 73.5})

    assert calculate_exam_average([], "math") == 73.5


def test_empty_results_return_zero(monkeypatch):
    _patch_get_exam_results(monkeypatch, {})

    assert calculate_exam_average([], "missing") == 0.0


def test_none_results_return_zero(monkeypatch):
    _patch_get_exam_results(monkeypatch, None)

    assert calculate_exam_average([], "missing") == 0.0


def test_average_of_zero_marks(monkeypatch):
    _patch_get_exam_results(monkeypatch, {"alice": 0, "bob": 0})

    assert calculate_exam_average([], "math") == 0.0


def test_average_of_decimal_marks(monkeypatch):
    _patch_get_exam_results(monkeypatch, {"alice": 10.5, "bob": 20.25})

    assert calculate_exam_average([], "math") == 15.38


def test_average_of_large_marks(monkeypatch):
    _patch_get_exam_results(
        monkeypatch,
        {"a": 1_000_000_000, "b": 2_000_000_000, "c": 3_000_000_000},
    )

    assert calculate_exam_average([], "math") == 2_000_000_000.0


def test_forwards_arguments_to_get_exam_results(monkeypatch):
    exams = [{"exam_id": "math", "results": {"alice": 10}}]
    received = {}

    def fake_get_exam_results(received_exams, received_exam_id):
        received["exams"] = received_exams
        received["exam_id"] = received_exam_id
        return {"alice": 10}

    monkeypatch.setattr(examination, "get_exam_results", fake_get_exam_results)

    result = calculate_exam_average(exams, "math")

    assert result == 10.0
    assert received["exams"] is exams
    assert received["exam_id"] == "math"


def test_non_numeric_mark_raises_type_error(monkeypatch):
    _patch_get_exam_results(monkeypatch, {"alice": "not a number"})

    with pytest.raises(TypeError):
        calculate_exam_average([], "math")


def test_unknown_exam_error_propagates(monkeypatch):
    def fake_get_exam_results(exams, exam_id):
        raise KeyError(exam_id)

    monkeypatch.setattr(examination, "get_exam_results", fake_get_exam_results)

    with pytest.raises(KeyError):
        calculate_exam_average([], "unknown")


def test_invalid_exams_error_propagates(monkeypatch):
    def fake_get_exam_results(exams, exam_id):
        if exams is None:
            raise TypeError("exams must be iterable")
        return {}

    monkeypatch.setattr(examination, "get_exam_results", fake_get_exam_results)

    with pytest.raises(TypeError, match="exams must be iterable"):
        calculate_exam_average(None, "math")
