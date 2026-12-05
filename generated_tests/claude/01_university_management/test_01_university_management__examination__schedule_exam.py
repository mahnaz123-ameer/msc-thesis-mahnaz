import pytest
from examination import schedule_exam


def test_schedule_new_exam():
    exams = {}
    assert schedule_exam(exams, "E1", "CS101", "2024-05-01", 120, "R1") == (True, "Exam scheduled")
    assert exams["E1"] == {
        "course_id": "CS101",
        "date": "2024-05-01",
        "duration_mins": 120,
        "room": "R1",
        "results": {},
    }


def test_duplicate_exam_id_rejected():
    exams = {}
    schedule_exam(exams, "E1", "CS101", "2024-05-01", 120, "R1")
    assert schedule_exam(exams, "E1", "MA201", "2024-05-02", 60, "R2") == (False, "Exam ID already exists")
    assert exams["E1"]["course_id"] == "CS101"


def test_zero_duration_rejected():
    exams = {}
    assert schedule_exam(exams, "E1", "CS101", "2024-05-01", 0, "R1") == (False, "Duration must be positive")
    assert exams == {}


def test_negative_duration_rejected():
    exams = {}
    assert schedule_exam(exams, "E1", "CS101", "2024-05-01", -30, "R1") == (False, "Duration must be positive")
    assert "E1" not in exams


def test_minimal_positive_duration_accepted():
    exams = {}
    assert schedule_exam(exams, "E1", "CS101", "2024-05-01", 1, "R1")[0] is True


def test_float_duration_accepted():
    exams = {}
    assert schedule_exam(exams, "E1", "CS101", "2024-05-01", 0.5, "R1")[0] is True
    assert exams["E1"]["duration_mins"] == 0.5


def test_duplicate_check_before_duration_check():
    exams = {"E1": {}}
    assert schedule_exam(exams, "E1", "CS101", "2024-05-01", -1, "R1") == (False, "Exam ID already exists")


def test_multiple_exams_scheduled():
    exams = {}
    schedule_exam(exams, "E1", "CS101", "2024-05-01", 120, "R1")
    schedule_exam(exams, "E2", "CS101", "2024-05-01", 120, "R1")
    assert set(exams) == {"E1", "E2"}


def test_results_dicts_are_independent():
    exams = {}
    schedule_exam(exams, "E1", "CS101", "d", 60, "R1")
    schedule_exam(exams, "E2", "CS102", "d", 60, "R2")
    exams["E1"]["results"]["S1"] = 50
    assert exams["E2"]["results"] == {}


def test_existing_exams_preserved():
    exams = {"E0": {"course_id": "X"}}
    schedule_exam(exams, "E1", "CS101", "d", 60, "R1")
    assert exams["E0"] == {"course_id": "X"}


def test_none_duration_raises_type_error():
    with pytest.raises(TypeError):
        schedule_exam({}, "E1", "CS101", "d", None, "R1")


def test_string_duration_raises_type_error():
    with pytest.raises(TypeError):
        schedule_exam({}, "E1", "CS101", "d", "60", "R1")


def test_none_exams_raises_type_error():
    with pytest.raises(TypeError):
        schedule_exam(None, "E1", "CS101", "d", 60, "R1")


def test_unhashable_exam_id_raises_type_error():
    with pytest.raises(TypeError):
        schedule_exam({}, ["E1"], "CS101", "d", 60, "R1")
