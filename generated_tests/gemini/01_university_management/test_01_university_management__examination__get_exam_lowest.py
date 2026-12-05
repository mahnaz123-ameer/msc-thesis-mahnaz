import pytest
from examination import get_exam_lowest


def test_get_exam_lowest_single_student():
    exams = {
        "EX01": {
            "course_id": "CS101",
            "results": {"student_1": 85},
        }
    }
    assert get_exam_lowest(exams, "EX01") == 85


def test_get_exam_lowest_multiple_students():
    exams = {
        "EX01": {
            "course_id": "CS101",
            "results": {
                "student_1": 85,
                "student_2": 42,
                "student_3": 90,
                "student_4": 67,
            },
        }
    }
    assert get_exam_lowest(exams, "EX01") == 42


def test_get_exam_lowest_tied_scores():
    exams = {
        "EX01": {
            "course_id": "CS101",
            "results": {
                "student_1": 50,
                "student_2": 50,
                "student_3": 75,
            },
        }
    }
    assert get_exam_lowest(exams, "EX01") == 50


def test_get_exam_lowest_all_same_scores():
    exams = {
        "EX01": {
            "course_id": "CS101",
            "results": {
                "student_1": 100,
                "student_2": 100,
                "student_3": 100,
            },
        }
    }
    assert get_exam_lowest(exams, "EX01") == 100


def test_get_exam_lowest_with_zero():
    exams = {
        "EX01": {
            "course_id": "CS101",
            "results": {
                "student_1": 0,
                "student_2": 55,
                "student_3": 80,
            },
        }
    }
    assert get_exam_lowest(exams, "EX01") == 0


def test_get_exam_lowest_with_negative_marks():
    exams = {
        "EX01": {
            "course_id": "CS101",
            "results": {
                "student_1": -5,
                "student_2": -15,
                "student_3": 10,
            },
        }
    }
    assert get_exam_lowest(exams, "EX01") == -15


def test_get_exam_lowest_with_float_marks():
    exams = {
        "EX01": {
            "course_id": "CS101",
            "results": {
                "student_1": 72.5,
                "student_2": 72.1,
                "student_3": 85.0,
            },
        }
    }
    assert get_exam_lowest(exams, "EX01") == 72.1


def test_get_exam_lowest_nonexistent_exam_id():
    exams = {
        "EX01": {
            "course_id": "CS101",
            "results": {"student_1": 90},
        }
    }
    assert get_exam_lowest(exams, "EX999") is None


def test_get_exam_lowest_empty_exams_dict():
    exams = {}
    assert get_exam_lowest(exams, "EX01") is None


def test_get_exam_lowest_exam_with_empty_results():
    exams = {
        "EX01": {
            "course_id": "CS101",
            "results": {},
        }
    }
    assert get_exam_lowest(exams, "EX01") is None


def test_get_exam_lowest_exam_without_results_key():
    exams = {
        "EX01": {
            "course_id": "CS101",
        }
    }
    assert get_exam_lowest(exams, "EX01") is None


def test_get_exam_lowest_multiple_exams_isolation():
    exams = {
        "EX01": {
            "results": {"student_1": 40, "student_2": 80},
        },
        "EX02": {
            "results": {"student_1": 10, "student_2": 95},
        },
    }
    assert get_exam_lowest(exams, "EX01") == 40
    assert get_exam_lowest(exams, "EX02") == 10


def test_get_exam_lowest_integer_exam_id():
    exams = {
        101: {
            "results": {"student_1": 60, "student_2": 75},
        }
    }
    assert get_exam_lowest(exams, 101) == 60


def test_get_exam_lowest_large_dataset():
    num_students = 1000
    results = {f"student_{i}": i for i in range(1, num_students + 1)}
    exams = {
        "EX_LARGE": {
            "results": results,
        }
    }
    assert get_exam_lowest(exams, "EX_LARGE") == 1


def test_get_exam_lowest_mock_none_results(monkeypatch):
    monkeypatch.setattr("examination.get_exam_results", lambda exams, exam_id: None)
    assert get_exam_lowest({}, "EX01") is None


def test_get_exam_lowest_mock_empty_results(monkeypatch):
    monkeypatch.setattr("examination.get_exam_results", lambda exams, exam_id: {})
    assert get_exam_lowest({}, "EX01") is None


def test_get_exam_lowest_mock_valid_results(monkeypatch):
    monkeypatch.setattr(
        "examination.get_exam_results",
        lambda exams, exam_id: {"s1": 33, "s2": 77, "s3": 99},
    )
    assert get_exam_lowest({}, "EX01") == 33


def test_get_exam_lowest_invalid_exams_type():
    with pytest.raises((TypeError, AttributeError)):
        get_exam_lowest(None, "EX01")
