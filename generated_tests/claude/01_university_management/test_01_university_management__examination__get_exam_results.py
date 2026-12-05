import pytest
from examination import get_exam_results


@pytest.fixture
def exams():
    return {
        "E1": {"course_id": "CS101", "results": {"S1": 80, "S2": 70}},
        "E2": {"course_id": "MA101", "results": {}},
    }


def test_returns_results_dict(exams):
    assert get_exam_results(exams, "E1") == {"S1": 80, "S2": 70}


def test_returns_same_object(exams):
    assert get_exam_results(exams, "E1") is exams["E1"]["results"]


def test_exam_with_no_results(exams):
    assert get_exam_results(exams, "E2") == {}


def test_unknown_exam_returns_empty_dict(exams):
    result = get_exam_results(exams, "E999")
    assert result == {}
    assert isinstance(result, dict)


def test_empty_exams_returns_empty_dict():
    assert get_exam_results({}, "E1") == {}


def test_none_exam_id_returns_empty_dict(exams):
    assert get_exam_results(exams, None) == {}


def test_missing_results_key_raises():
    with pytest.raises(KeyError):
        get_exam_results({"E1": {"course_id": "CS101"}}, "E1")


def test_none_exams_raises():
    with pytest.raises(TypeError):
        get_exam_results(None, "E1")
