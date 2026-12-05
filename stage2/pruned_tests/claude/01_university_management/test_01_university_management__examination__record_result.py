import pytest
from examination import record_result


@pytest.fixture
def exams():
    return {
        "E1": {"course_id": "CS101", "date": "2024-05-01", "duration_mins": 120, "room": "R1", "results": {}},
    }


def test_record_valid_result(exams):
    assert record_result(exams, "E1", "S1", 75) == (True, "Result recorded")
    assert exams["E1"]["results"] == {"S1": 75}


def test_exam_not_found(exams):
    assert record_result(exams, "E9", "S1", 75) == (False, "Exam not found")
    assert exams["E1"]["results"] == {}


def test_marks_zero_allowed(exams):
    assert record_result(exams, "E1", "S1", 0) == (True, "Result recorded")
    assert exams["E1"]["results"]["S1"] == 0


def test_marks_hundred_allowed(exams):
    assert record_result(exams, "E1", "S1", 100) == (True, "Result recorded")


def test_negative_marks_rejected(exams):
    assert record_result(exams, "E1", "S1", -1) == (False, "Marks must be between 0 and 100")
    assert exams["E1"]["results"] == {}


def test_marks_above_hundred_rejected(exams):
    assert record_result(exams, "E1", "S1", 101) == (False, "Marks must be between 0 and 100")
    assert "S1" not in exams["E1"]["results"]


def test_float_marks_accepted(exams):
    assert record_result(exams, "E1", "S1", 67.5) == (True, "Result recorded")
    assert exams["E1"]["results"]["S1"] == 67.5


def test_float_just_over_hundred_rejected(exams):
    assert record_result(exams, "E1", "S1", 100.01)[0] is False


def test_overwrite_existing_result(exams):
    record_result(exams, "E1", "S1", 50)
    assert record_result(exams, "E1", "S1", 80) == (True, "Result recorded")
    assert exams["E1"]["results"]["S1"] == 80


def test_multiple_students(exams):
    record_result(exams, "E1", "S1", 50)
    record_result(exams, "E1", "S2", 60)
    assert exams["E1"]["results"] == {"S1": 50, "S2": 60}


def test_exam_check_before_marks_check(exams):
    assert record_result(exams, "E9", "S1", 500) == (False, "Exam not found")


def test_empty_exams():
    assert record_result({}, "E1", "S1", 50) == (False, "Exam not found")


def test_string_marks_raises_type_error(exams):
    with pytest.raises(TypeError):
        record_result(exams, "E1", "S1", "50")


def test_none_marks_raises_type_error(exams):
    with pytest.raises(TypeError):
        record_result(exams, "E1", "S1", None)


def test_missing_results_key_raises_keyerror():
    with pytest.raises(KeyError):
        record_result({"E1": {}}, "E1", "S1", 50)


def test_none_exams_raises_type_error():
    with pytest.raises(TypeError):
        record_result(None, "E1", "S1", 50)
