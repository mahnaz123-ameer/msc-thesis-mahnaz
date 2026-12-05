import pytest

from examination import get_top_performers


def _exams(results):
    return {"exam-1": {"course_id": "CS101", "results": results}}


def test_returns_top_n_students_in_descending_score_order():
    exams = _exams({"alice": 78, "bob": 95, "charlie": 88, "dave": 62})
    assert get_top_performers(exams, "exam-1", top_n=3) == [
        ("bob", 95),
        ("charlie", 88),
        ("alice", 78),
    ]


def test_defaults_to_top_five_performers():
    exams = _exams({
        "student-1": 45,
        "student-2": 99,
        "student-3": 72,
        "student-4": 88,
        "student-5": 61,
        "student-6": 94,
        "student-7": 53,
    })
    assert get_top_performers(exams, "exam-1") == [
        ("student-2", 99),
        ("student-6", 94),
        ("student-4", 88),
        ("student-3", 72),
        ("student-5", 61),
    ]


def test_returns_every_result_when_fewer_than_top_n():
    exams = _exams({"alice": 70, "bob": 80})
    assert get_top_performers(exams, "exam-1", top_n=5) == [
        ("bob", 80),
        ("alice", 70),
    ]


def test_returns_every_result_when_top_n_equals_number_of_results():
    exams = _exams({"alice": 70, "bob": 80, "carol": 90})
    assert get_top_performers(exams, "exam-1", top_n=3) == [
        ("carol", 90),
        ("bob", 80),
        ("alice", 70),
    ]


def test_returns_only_highest_performer_when_top_n_is_one():
    exams = _exams({"alice": 70, "bob": 80, "carol": 90})
    assert get_top_performers(exams, "exam-1", top_n=1) == [("carol", 90)]


def test_returns_empty_list_when_top_n_is_zero():
    exams = _exams({"alice": 70, "bob": 80})
    assert get_top_performers(exams, "exam-1", top_n=0) == []


def test_returns_empty_list_for_unknown_exam():
    exams = _exams({"alice": 70})
    assert get_top_performers(exams, "missing-exam") == []


def test_returns_empty_list_for_exam_with_no_results():
    exams = _exams({})
    assert get_top_performers(exams, "exam-1") == []


def test_returns_empty_list_when_exams_mapping_is_empty():
    assert get_top_performers({}, "exam-1") == []


def test_handles_boundary_scores():
    exams = _exams({"zero": 0, "passing": 40, "full": 100})
    assert get_top_performers(exams, "exam-1", top_n=3) == [
        ("full", 100),
        ("passing", 40),
        ("zero", 0),
    ]


def test_tied_scores_are_all_included_in_top_results():
    exams = _exams({"alice": 90, "bob": 90, "carol": 80})
    result = get_top_performers(exams, "exam-1", top_n=2)
    assert len(result) == 2
    assert set(result) == {("alice", 90), ("bob", 90)}


def test_does_not_modify_exam_results():
    results = {"alice": 70, "bob": 90, "carol": 80}
    exams = _exams(results)
    original = results.copy()
    get_top_performers(exams, "exam-1", top_n=2)
    assert exams["exam-1"]["results"] == original


def test_returns_a_new_list_on_each_call():
    exams = _exams({"alice": 70, "bob": 90})
    first = get_top_performers(exams, "exam-1", top_n=2)
    second = get_top_performers(exams, "exam-1", top_n=2)
    assert first == second
    assert first is not second


def test_non_integer_top_n_raises_type_error():
    exams = _exams({"alice": 70, "bob": 80})
    with pytest.raises(TypeError):
        get_top_performers(exams, "exam-1", top_n="1")
