import pytest

from examination import cancel_exam


def test_cancel_existing_exam_returns_success_tuple():
    exams = {"exam-1": {"course": "CS101", "room": "A1"}}

    result = cancel_exam(exams, "exam-1")

    assert result == (True, "Exam cancelled")
    assert exams == {}


def test_cancel_exam_removes_only_the_requested_exam():
    exams = {
        "exam-1": {"course": "CS101"},
        "exam-2": {"course": "CS102"},
        "exam-3": {"course": "CS103"},
    }

    result = cancel_exam(exams, "exam-2")

    assert result == (True, "Exam cancelled")
    assert exams == {
        "exam-1": {"course": "CS101"},
        "exam-3": {"course": "CS103"},
    }


def test_cancelled_exam_is_no_longer_present():
    exams = {"exam-1": {"course": "CS101"}}

    cancel_exam(exams, "exam-1")

    assert "exam-1" not in exams


def test_cancel_missing_exam_returns_not_found():
    exams = {"exam-1": {"course": "CS101"}}

    result = cancel_exam(exams, "exam-2")

    assert result == (False, "Exam not found")
    assert exams == {"exam-1": {"course": "CS101"}}


def test_cancel_from_empty_exams_returns_not_found():
    exams = {}

    result = cancel_exam(exams, "exam-1")

    assert result == (False, "Exam not found")
    assert exams == {}


def test_cancel_missing_exam_does_not_mutate_other_exams():
    exams = {
        "exam-1": {"course": "CS101"},
        "exam-2": {"course": "CS102"},
    }
    original_exams = exams.copy()

    result = cancel_exam(exams, "exam-3")

    assert result == (False, "Exam not found")
    assert exams == original_exams


def test_cancelling_an_exam_twice_returns_not_found_the_second_time():
    exams = {"exam-1": {"course": "CS101"}}

    first_result = cancel_exam(exams, "exam-1")
    second_result = cancel_exam(exams, "exam-1")

    assert first_result == (True, "Exam cancelled")
    assert second_result == (False, "Exam not found")
    assert exams == {}


@pytest.mark.parametrize("exam_id", [0, "", None, ()])
def test_cancel_exam_with_falsy_but_valid_key(exam_id):
    exams = {
        exam_id: {"course": "CS101"},
        "exam-other": {"course": "CS102"},
    }

    result = cancel_exam(exams, exam_id)

    assert result == (True, "Exam cancelled")
    assert exam_id not in exams
    assert exams == {"exam-other": {"course": "CS102"}}


def test_exam_with_falsy_value_can_still_be_cancelled():
    exams = {"exam-1": None, "exam-2": ""}

    result = cancel_exam(exams, "exam-1")

    assert result == (True, "Exam cancelled")
    assert exams == {"exam-2": ""}


@pytest.mark.parametrize("exam_id", [[], {}, set()])
def test_unhashable_exam_id_raises_type_error(exam_id):
    exams = {"exam-1": {"course": "CS101"}}

    with pytest.raises(TypeError):
        cancel_exam(exams, exam_id)

    assert exams == {"exam-1": {"course": "CS101"}}


def test_none_exams_raises_type_error():
    with pytest.raises(TypeError):
        cancel_exam(None, "exam-1")


def test_list_exams_raises_type_error_when_exam_is_present():
    exams = ["exam-1", "exam-2"]

    with pytest.raises(TypeError):
        cancel_exam(exams, "exam-1")

    assert exams == ["exam-1", "exam-2"]
