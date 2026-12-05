import pytest

from examination import get_exam_highest


def test_returns_highest_marks_among_several_students():
    exams = {"E1": {"results": {"S1": 80, "S2": 95, "S3": 60}}}
    assert get_exam_highest(exams, "E1") == 95


def test_returns_only_result_for_single_student():
    exams = {"E1": {"results": {"S1": 42}}}
    assert get_exam_highest(exams, "E1") == 42


def test_returns_tied_highest_value():
    exams = {"E1": {"results": {"S1": 70, "S2": 70, "S3": 55}}}
    assert get_exam_highest(exams, "E1") == 70


def test_returns_zero_when_highest_marks_are_zero():
    exams = {"E1": {"results": {"S1": 0, "S2": 0}}}
    result = get_exam_highest(exams, "E1")
    assert result == 0
    assert result is not None


def test_returns_float_marks_exactly():
    exams = {"E1": {"results": {"S1": 88.5, "S2": 88.25, "S3": 72.75}}}
    assert get_exam_highest(exams, "E1") == 88.5


def test_handles_negative_marks():
    exams = {"E1": {"results": {"S1": -10, "S2": -3, "S3": -7}}}
    assert get_exam_highest(exams, "E1") == -3


def test_handles_full_marks():
    exams = {"E1": {"results": {"S1": 100, "S2": 99.5}}}
    assert get_exam_highest(exams, "E1") == 100


def test_ignores_results_from_other_exams():
    exams = {
        "E1": {"results": {"S1": 60, "S2": 75}},
        "E2": {"results": {"S1": 100}},
    }
    assert get_exam_highest(exams, "E1") == 75


def test_does_not_modify_input_exams():
    exams = {
        "E1": {"course_id": "CS101", "results": {"S1": 60, "S2": 75}},
    }
    before = {
        "E1": {"course_id": "CS101", "results": {"S1": 60, "S2": 75}},
    }
    get_exam_highest(exams, "E1")
    assert exams == before


def test_returns_none_for_exam_with_empty_results():
    exams = {"E1": {"results": {}}}
    assert get_exam_highest(exams, "E1") is None


def test_returns_none_for_unknown_exam():
    exams = {"E1": {"results": {"S1": 80}}}
    assert get_exam_highest(exams, "E999") is None


def test_returns_none_for_empty_exams_mapping():
    assert get_exam_highest({}, "E1") is None


def test_returns_none_when_exam_id_is_none_and_not_present():
    exams = {"E1": {"results": {"S1": 80}}}
    assert get_exam_highest(exams, None) is None


def test_raises_key_error_when_exam_has_no_results_key():
    exams = {"E1": {"course_id": "CS101"}}
    with pytest.raises(KeyError):
        get_exam_highest(exams, "E1")


def test_raises_type_error_when_exams_is_none():
    with pytest.raises(TypeError):
        get_exam_highest(None, "E1")


def test_raises_type_error_when_exam_id_is_unhashable():
    exams = {"E1": {"results": {"S1": 80}}}
    with pytest.raises(TypeError):
        get_exam_highest(exams, ["E1"])


def test_raises_type_error_when_marks_are_incomparable():
    exams = {"E1": {"results": {"S1": 50, "S2": "excellent"}}}
    with pytest.raises(TypeError):
        get_exam_highest(exams, "E1")


def test_raises_attribute_error_when_results_is_not_a_mapping():
    exams = {"E1": {"results": ["S1", 80]}}
    with pytest.raises(AttributeError):
        get_exam_highest(exams, "E1")
