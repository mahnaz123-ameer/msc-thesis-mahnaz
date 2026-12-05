import pytest

from examination import get_exam_results


def test_returns_results_for_existing_exam():
    exams = {"math": {"results": {"alice": 90, "bob": 75}}}
    assert get_exam_results(exams, "math") == {"alice": 90, "bob": 75}


def test_returns_results_from_correct_exam_among_multiple():
    exams = {
        "math": {"results": [100, 90]},
        "history": {"results": [80, 70]},
    }
    assert get_exam_results(exams, "history") == [80, 70]


def test_returns_empty_dict_for_missing_exam_id():
    exams = {"math": {"results": [100]}}
    assert get_exam_results(exams, "science") == {}


def test_returns_empty_dict_when_exams_is_empty():
    assert get_exam_results({}, "math") == {}


def test_returns_empty_results_list():
    exams = {"math": {"results": []}}
    assert get_exam_results(exams, "math") == []


def test_returns_empty_results_dict():
    exams = {"math": {"results": {}}}
    assert get_exam_results(exams, "math") == {}


def test_returns_the_same_results_object():
    results = [88, 92]
    exams = {"math": {"results": results}}
    assert get_exam_results(exams, "math") is results


def test_supports_none_as_existing_exam_id():
    exams = {None: {"results": ["result"]}}
    assert get_exam_results(exams, None) == ["result"]


def test_supports_integer_exam_id():
    exams = {1: {"results": "passed"}}
    assert get_exam_results(exams, 1) == "passed"


def test_missing_exam_id_of_unusual_type_returns_empty_dict():
    exams = {"math": {"results": [1]}}
    assert get_exam_results(exams, None) == {}
    assert get_exam_results(exams, "") == {}


def test_raises_type_error_when_exams_is_none():
    with pytest.raises(TypeError):
        get_exam_results(None, "math")


def test_raises_type_error_when_exam_id_is_unhashable():
    with pytest.raises(TypeError):
        get_exam_results({"math": {"results": []}}, ["math"])


def test_raises_key_error_when_matching_exam_has_no_results_key():
    with pytest.raises(KeyError):
        get_exam_results({"math": {}}, "math")


def test_does_not_modify_exams_mapping():
    exams = {"math": {"results": [90]}}
    original = {"math": {"results": [90]}}
    get_exam_results(exams, "math")
    assert exams == original
