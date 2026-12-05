from examination import get_student_result
import pytest


def test_get_student_result_returns_result_for_existing_student():
    exams = {
        "exam1": {
            "results": {
                "student1": 85,
                "student2": 92,
            }
        }
    }

    assert get_student_result(exams, "exam1", "student1") == 85


def test_get_student_result_selects_correct_exam():
    exams = {
        "exam1": {"results": {"student1": 70}},
        "exam2": {"results": {"student1": 90}},
    }

    assert get_student_result(exams, "exam2", "student1") == 90
    assert get_student_result(exams, "exam1", "student1") == 70


def test_get_student_result_returns_none_when_exam_not_found():
    exams = {
        "exam1": {
            "results": {
                "student1": 85,
            }
        }
    }

    assert get_student_result(exams, "missing_exam", "student1") is None


def test_get_student_result_returns_none_when_student_not_found():
    exams = {
        "exam1": {
            "results": {
                "student1": 85,
            }
        }
    }

    assert get_student_result(exams, "exam1", "student2") is None


def test_get_student_result_with_empty_exams():
    assert get_student_result({}, "exam1", "student1") is None


def test_get_student_result_with_empty_results():
    exams = {"exam1": {"results": {}}}

    assert get_student_result(exams, "exam1", "student1") is None


def test_get_student_result_returns_falsy_result_values():
    exams = {
        "exam1": {
            "results": {
                "student_zero": 0,
                "student_false": False,
                "student_empty": "",
                "student_none": None,
            }
        }
    }

    assert get_student_result(exams, "exam1", "student_zero") == 0
    assert get_student_result(exams, "exam1", "student_zero") is not False
    assert get_student_result(exams, "exam1", "student_false") is False
    assert get_student_result(exams, "exam1", "student_empty") == ""
    assert get_student_result(exams, "exam1", "student_none") is None


def test_get_student_result_with_non_string_identifiers():
    exams = {
        101: {
            "results": {
                1: "A",
                (2, 3): "B",
            }
        }
    }

    assert get_student_result(exams, 101, 1) == "A"
    assert get_student_result(exams, 101, (2, 3)) == "B"
    assert get_student_result(exams, 101, 999) is None


def test_get_student_result_raises_when_results_key_missing():
    exams = {"exam1": {"name": "Math"}}

    with pytest.raises(KeyError):
        get_student_result(exams, "exam1", "student1")


def test_get_student_result_raises_when_exams_is_none():
    with pytest.raises(TypeError):
        get_student_result(None, "exam1", "student1")


def test_get_student_result_raises_when_results_is_not_a_mapping():
    exams = {"exam1": {"results": None}}

    with pytest.raises(AttributeError):
        get_student_result(exams, "exam1", "student1")
