import pytest
from examination import get_student_exam_history


@pytest.fixture
def exams():
    return {
        "E1": {"course_id": "CS101", "date": "2024-05-01", "room": "R1", "results": {"S1": 75, "S2": 30}},
        "E2": {"course_id": "MA201", "date": "2024-05-10", "room": "R2", "results": {"S1": 88}},
        "E3": {"course_id": "PH301", "date": "2024-06-01", "room": "R3", "results": {}},
    }


def test_history_for_student_in_multiple_exams(exams):
    assert get_student_exam_history(exams, "S1") == {
        "E1": {"course_id": "CS101", "date": "2024-05-01", "marks": 75},
        "E2": {"course_id": "MA201", "date": "2024-05-10", "marks": 88},
    }


def test_history_for_student_in_one_exam(exams):
    assert get_student_exam_history(exams, "S2") == {
        "E1": {"course_id": "CS101", "date": "2024-05-01", "marks": 30},
    }


def test_student_with_no_results(exams):
    assert get_student_exam_history(exams, "S99") == {}


def test_empty_exams():
    assert get_student_exam_history({}, "S1") == {}


def test_entry_has_exactly_expected_keys(exams):
    entry = get_student_exam_history(exams, "S1")["E1"]
    assert set(entry) == {"course_id", "date", "marks"}


def test_room_not_included(exams):
    for entry in get_student_exam_history(exams, "S1").values():
        assert "room" not in entry


def test_zero_marks_included():
    exams = {"E1": {"course_id": "C", "date": "d", "results": {"S1": 0}}}
    assert get_student_exam_history(exams, "S1") == {"E1": {"course_id": "C", "date": "d", "marks": 0}}


def test_none_marks_included():
    exams = {"E1": {"course_id": "C", "date": "d", "results": {"S1": None}}}
    assert get_student_exam_history(exams, "S1")["E1"]["marks"] is None


def test_does_not_modify_exams(exams):
    before = {k: dict(v["results"]) for k, v in exams.items()}
    get_student_exam_history(exams, "S1")
    assert {k: dict(v["results"]) for k, v in exams.items()} == before


def test_returns_new_dict_each_call(exams):
    a = get_student_exam_history(exams, "S1")
    b = get_student_exam_history(exams, "S1")
    assert a == b
    assert a is not b


def test_student_id_type_sensitive():
    exams = {"E1": {"course_id": "C", "date": "d", "results": {1: 50}}}
    assert get_student_exam_history(exams, "1") == {}
    assert get_student_exam_history(exams, 1)["E1"]["marks"] == 50


def test_missing_results_key_raises_keyerror():
    with pytest.raises(KeyError):
        get_student_exam_history({"E1": {"course_id": "C", "date": "d"}}, "S1")


def test_missing_date_key_raises_keyerror_when_student_present():
    with pytest.raises(KeyError):
        get_student_exam_history({"E1": {"course_id": "C", "results": {"S1": 1}}}, "S1")


def test_missing_date_ok_when_student_absent():
    assert get_student_exam_history({"E1": {"course_id": "C", "results": {}}}, "S1") == {}


def test_none_exams_raises_attribute_error():
    with pytest.raises(AttributeError):
        get_student_exam_history(None, "S1")


def test_unhashable_student_id_raises_type_error(exams):
    with pytest.raises(TypeError):
        get_student_exam_history(exams, ["S1"])
