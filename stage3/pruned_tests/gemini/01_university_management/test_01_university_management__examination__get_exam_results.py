import pytest
from examination import get_exam_results


def test_get_exam_results_normal():
    exams = {
        "EXAM001": {
            "title": "Mathematics",
            "results": {"student_1": 85, "student_2": 92},
        }
    }
    result = get_exam_results(exams, "EXAM001")
    assert result == {"student_1": 85, "student_2": 92}


def test_get_exam_results_multiple_exams():
    exams = {
        "EXAM001": {"results": {"s1": 90}},
        "EXAM002": {"results": {"s2": 75, "s3": 88}},
    }
    assert get_exam_results(exams, "EXAM001") == {"s1": 90}
    assert get_exam_results(exams, "EXAM002") == {"s2": 75, "s3": 88}


def test_get_exam_results_empty_results_dict():
    exams = {"EXAM001": {"title": "Physics", "results": {}}}
    assert get_exam_results(exams, "EXAM001") == {}


def test_get_exam_results_exam_id_not_found():
    exams = {"EXAM001": {"results": {"s1": 90}}}
    assert get_exam_results(exams, "EXAM999") == {}


def test_get_exam_results_empty_exams_dict():
    exams = {}
    assert get_exam_results(exams, "EXAM001") == {}


def test_get_exam_results_integer_exam_id():
    exams = {101: {"results": {"s1": 100}}}
    assert get_exam_results(exams, 101) == {"s1": 100}
    assert get_exam_results(exams, 999) == {}


def test_get_exam_results_none_exam_id():
    exams = {None: {"results": {"s1": 50}}}
    assert get_exam_results(exams, None) == {"s1": 50}
    assert get_exam_results(exams, "EXAM001") == {}


def test_get_exam_results_list_format_results():
    exams = {"EXAM001": {"results": [85, 92, 78]}}
    assert get_exam_results(exams, "EXAM001") == [85, 92, 78]


def test_get_exam_results_missing_results_key_raises_key_error():
    exams = {"EXAM001": {"title": "Chemistry"}}
    with pytest.raises(KeyError):
        get_exam_results(exams, "EXAM001")


def test_get_exam_results_non_subscriptable_exam_value_raises_type_error():
    exams = {"EXAM001": None}
    with pytest.raises(TypeError):
        get_exam_results(exams, "EXAM001")


def test_get_exam_results_invalid_exams_type_raises_type_error():
    with pytest.raises(TypeError):
        get_exam_results(None, "EXAM001")

    with pytest.raises(TypeError):
        get_exam_results(12345, "EXAM001")
