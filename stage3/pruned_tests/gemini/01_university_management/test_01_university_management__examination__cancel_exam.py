import pytest
from examination import cancel_exam


def test_cancel_exam_success_single():
    exams = {"EXAM101": {"subject": "Math", "date": "2025-05-10"}}
    success, message = cancel_exam(exams, "EXAM101")

    assert success is True
    assert message == "Exam cancelled"
    assert "EXAM101" not in exams
    assert exams == {}


def test_cancel_exam_success_multiple():
    exams = {
        "EXAM101": {"subject": "Math"},
        "EXAM102": {"subject": "Physics"},
        "EXAM103": {"subject": "Chemistry"},
    }
    success, message = cancel_exam(exams, "EXAM102")

    assert success is True
    assert message == "Exam cancelled"
    assert "EXAM102" not in exams
    assert "EXAM101" in exams
    assert "EXAM103" in exams
    assert len(exams) == 2


def test_cancel_exam_not_found_empty_dict():
    exams = {}
    success, message = cancel_exam(exams, "EXAM999")

    assert success is False
    assert message == "Exam not found"
    assert exams == {}


def test_cancel_exam_not_found_existing_keys():
    exams = {"EXAM101": {"subject": "Math"}}
    success, message = cancel_exam(exams, "EXAM999")

    assert success is False
    assert message == "Exam not found"
    assert "EXAM101" in exams
    assert len(exams) == 1


def test_cancel_exam_twice():
    exams = {"EXAM101": {"subject": "Math"}}

    # First cancellation succeeds
    success1, message1 = cancel_exam(exams, "EXAM101")
    assert success1 is True
    assert message1 == "Exam cancelled"

    # Second cancellation fails because the exam is already removed
    success2, message2 = cancel_exam(exams, "EXAM101")
    assert success2 is False
    assert message2 == "Exam not found"


def test_cancel_exam_integer_id():
    exams = {101: "Midterm", 102: "Final"}
    success, message = cancel_exam(exams, 101)

    assert success is True
    assert message == "Exam cancelled"
    assert 101 not in exams
    assert 102 in exams


def test_cancel_exam_none_id():
    exams = {None: "Unassigned Exam", "EXAM101": "Scheduled Exam"}
    success, message = cancel_exam(exams, None)

    assert success is True
    assert message == "Exam cancelled"
    assert None not in exams
    assert "EXAM101" in exams


def test_cancel_exam_unhashable_id_raises_type_error():
    exams = {"EXAM101": {"subject": "Math"}}
    with pytest.raises(TypeError):
        cancel_exam(exams, ["unhashable", "list"])


def test_cancel_exam_invalid_exams_container():
    with pytest.raises(TypeError):
        cancel_exam(None, "EXAM101")
