import pytest
from examination import get_top_performers


@pytest.fixture
def exams():
    return {
        "E1": {"results": {"S1": 60, "S2": 95, "S3": 80, "S4": 70, "S5": 50, "S6": 85, "S7": 40}},
        "E2": {"results": {"S1": 75, "S2": 90}},
        "E3": {"results": {}},
    }


def test_default_top_five(exams):
    assert get_top_performers(exams, "E1") == [
        ("S2", 95), ("S6", 85), ("S3", 80), ("S4", 70), ("S1", 60)
    ]


def test_custom_top_n(exams):
    assert get_top_performers(exams, "E1", top_n=2) == [("S2", 95), ("S6", 85)]


def test_top_one(exams):
    assert get_top_performers(exams, "E1", top_n=1) == [("S2", 95)]


def test_fewer_results_than_top_n(exams):
    assert get_top_performers(exams, "E2") == [("S2", 90), ("S1", 75)]


def test_top_n_zero_returns_empty(exams):
    assert get_top_performers(exams, "E1", top_n=0) == []


def test_results_sorted_descending(exams):
    marks = [m for _, m in get_top_performers(exams, "E1", top_n=10)]
    assert marks == sorted(marks, reverse=True)
    assert len(marks) == 7


def test_ties_keep_original_order():
    exams = {"E": {"results": {"A": 80, "B": 80, "C": 90}}}
    assert get_top_performers(exams, "E") == [("C", 90), ("A", 80), ("B", 80)]


def test_negative_top_n_slices_from_end(exams):
    assert get_top_performers(exams, "E2", top_n=-1) == [("S2", 90)]


def test_no_results_returns_empty_list(exams):
    assert get_top_performers(exams, "E3") == []


def test_unknown_exam_returns_empty_list(exams):
    assert get_top_performers(exams, "E999") == []


def test_does_not_modify_results(exams):
    get_top_performers(exams, "E2")
    assert exams["E2"]["results"] == {"S1": 75, "S2": 90}


def test_invalid_top_n_type_raises(exams):
    with pytest.raises(TypeError):
        get_top_performers(exams, "E1", top_n="3")


def test_none_exams_raises():
    with pytest.raises(TypeError):
        get_top_performers(None, "E1")
