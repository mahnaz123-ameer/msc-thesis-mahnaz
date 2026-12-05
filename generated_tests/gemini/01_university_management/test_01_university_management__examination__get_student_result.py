import pytest
from examination import get_student_result


def test_get_student_result_success():
    exams = {
        "EXAM101": {
            "name": "Midterm",
            "results": {
                "STU001": 85,
                "STU002": 92,
            },
        }
    }
    result = get_student_result(exams, "EXAM101", "STU001")
    assert result == 85


def test_get_student_result_dict_value():
    exams = {
        "EXAM101": {
            "results": {
                "STU001": {"score": 88, "grade": "B+"},
            }
        }
    }
    result = get_student_result(exams, "EXAM101", "STU001")
    assert result == {"score": 88, "grade": "B+"}


def test_get_student_result_falsy_values():
    exams = {
        "EXAM101": {
            "results": {
                "STU_ZERO": 0,
                "STU_FALSE": False,
                "STU_EMPTY": "",
                "STU_NONE": None,
            }
        }
    }
    assert get_student_result(exams, "EXAM101", "STU_ZERO") == 0
    assert get_student_result(exams, "EXAM101", "STU_FALSE") is False
    assert get_student_result(exams, "EXAM101", "STU_EMPTY") == ""
    assert get_student_result(exams, "EXAM101", "STU_NONE") is None


def test_get_student_result_exam_not_found():
    exams = {
        "EXAM101": {
            "results": {"STU001": 90}
        }
    }
    assert get_student_result(exams, "NON_EXISTENT_EXAM", "STU001") is None


def test_get_student_result_student_not_found():
    exams = {
        "EXAM101": {
            "results": {"STU001": 90}
        }
    }
    assert get_student_result(exams, "EXAM101", "NON_EXISTENT_STUDENT") is None


def test_get_student_result_empty_exams():
    assert get_student_result({}, "EXAM101", "STU001") is None


def test_get_student_result_empty_results():
    exams = {
        "EXAM101": {
            "results": {}
        }
    }
    assert get_student_result(exams, "EXAM101", "STU001") is None


def test_get_student_result_integer_ids():
    exams = {
        101: {
            "results": {
                1: 75,
                2: 82,
            }
        }
    }
    assert get_student_result(exams, 101, 1) == 75
    assert get_student_result(exams, 101, 999) is None
    assert get_student_result(exams, 999, 1) is None


def test_get_student_result_missing_results_key():
    exams = {
        "EXAM101": {
            "name": "Final"
        }
    }
    with pytest.raises(KeyError):
        get_student_result(exams, "EXAM101", "STU001")


def test_get_student_result_invalid_results_type():
    exams = {
        "EXAM101": {
            "results": [85, 90]  # list instead of dict, has no .get method
        }
    }
    with pytest.raises(AttributeError):
        get_student_result(exams, "EXAM101", "STU001")


def test_get_student_result_invalid_exams_type():
    with pytest.raises(TypeError):
        get_student_result(None, "EXAM101", "STU001")
