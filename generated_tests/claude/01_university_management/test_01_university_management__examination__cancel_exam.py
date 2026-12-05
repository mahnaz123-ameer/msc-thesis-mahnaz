import pytest
from examination import cancel_exam


@pytest.fixture
def exams():
    return {
        "E1": {"course_id": "CS101", "results": {"S1": 80}},
        "E2": {"course_id": "MA101", "results": {}},
    }


def test_cancel_existing_exam(exams):
    assert cancel_exam(exams, "E1") == (True, "Exam cancelled")
    assert "E1" not in exams


def test_cancel_leaves_other_exams(exams):
    cancel_exam(exams, "E1")
    assert "E2" in exams
    assert len(exams) == 1


def test_cancel_last_exam_leaves_empty():
    exams = {"E1": {"results": {}}}
    cancel_exam(exams, "E1")
    assert exams == {}


def test_cancel_twice_second_fails(exams):
    cancel_exam(exams, "E1")
    assert cancel_exam(exams, "E1") == (False, "Exam not found")


def test_cancel_unknown_exam(exams):
    assert cancel_exam(exams, "E999") == (False, "Exam not found")
    assert len(exams) == 2


def test_cancel_from_empty_dict():
    assert cancel_exam({}, "E1") == (False, "Exam not found")


def test_none_exam_id(exams):
    assert cancel_exam(exams, None) == (False, "Exam not found")


def test_none_exams_raises():
    with pytest.raises(TypeError):
        cancel_exam(None, "E1")
