import pytest
from examination import get_exam_highest


def test_exam_highest_single_student():
    exams = {"CS101": {"results": {"student_1": 85}}}
    assert get_exam_highest(exams, "CS101") == 85


def test_exam_highest_multiple_students():
    exams = {"CS101": {"results": {"student_1": 70, "student_2": 95, "student_3": 82}}}
    assert get_exam_highest(exams, "CS101") == 95


def test_exam_highest_tied_scores():
    exams = {"CS101": {"results": {"student_1": 95, "student_2": 95, "student_3": 80}}}
    assert get_exam_highest(exams, "CS101") == 95


def test_exam_highest_all_same_scores():
    exams = {"CS101": {"results": {"student_1": 88, "student_2": 88, "student_3": 88}}}
    assert get_exam_highest(exams, "CS101") == 88


def test_exam_highest_float_marks():
    exams = {"CS101": {"results": {"student_1": 88.5, "student_2": 92.75, "student_3": 92.5}}}
    assert get_exam_highest(exams, "CS101") == 92.75


def test_exam_highest_zero_marks():
    exams = {"CS101": {"results": {"student_1": 0, "student_2": 0}}}
    result = get_exam_highest(exams, "CS101")
    assert result == 0
    assert result is not None


def test_exam_highest_negative_marks():
    exams = {"CS101": {"results": {"student_1": -10, "student_2": -5, "student_3": -20}}}
    assert get_exam_highest(exams, "CS101") == -5


def test_exam_highest_multiple_exams_isolation():
    exams = {
        "CS101": {"results": {"student_1": 75, "student_2": 85}},
        "MATH201": {"results": {"student_1": 95, "student_2": 99}},
    }
    assert get_exam_highest(exams, "CS101") == 85
    assert get_exam_highest(exams, "MATH201") == 99


def test_exam_highest_empty_results():
    exams = {"CS101": {"results": {}}}
    assert get_exam_highest(exams, "CS101") is None


def test_exam_highest_none_results():
    exams = {"CS101": {"results": None}}
    assert get_exam_highest(exams, "CS101") is None


def test_exam_highest_missing_results_key():
    exams = {"CS101": {}}
    assert get_exam_highest(exams, "CS101") is None


def test_exam_highest_exam_not_found():
    exams = {"CS101": {"results": {"student_1": 90}}}
    assert get_exam_highest(exams, "NONEXISTENT") is None


def test_exam_highest_empty_exams_dict():
    assert get_exam_highest({}, "CS101") is None


def test_exam_highest_none_exam_id():
    exams = {"CS101": {"results": {"student_1": 90}}}
    assert get_exam_highest(exams, None) is None


def test_exam_highest_empty_string_exam_id():
    exams = {"CS101": {"results": {"student_1": 90}}}
    assert get_exam_highest(exams, "") is None


def test_exam_highest_large_dataset():
    results = {f"student_{i}": i for i in range(1000)}
    exams = {"CS101": {"results": results}}
    assert get_exam_highest(exams, "CS101") == 999


def test_exam_highest_invalid_exams_none():
    with pytest.raises((TypeError, AttributeError)):
        get_exam_highest(None, "CS101")


def test_exam_highest_invalid_exams_type():
    with pytest.raises((TypeError, AttributeError)):
        get_exam_highest(["not", "a", "dict"], "CS101")


def test_exam_highest_incomparable_marks():
    exams = {"CS101": {"results": {"student_1": 100, "student_2": "not_a_number"}}}
    with pytest.raises(TypeError):
        get_exam_highest(exams, "CS101")
