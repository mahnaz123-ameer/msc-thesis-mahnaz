from examination import get_exams_by_course
import pytest

def test_get_exams_by_course_normal():
    exams = {
        "E1": {"course_id": "CS101", "date": "2023-05-01"},
        "E2": {"course_id": "MATH101", "date": "2023-05-02"},
        "E3": {"course_id": "CS101", "date": "2023-05-03"}
    }
    result = get_exams_by_course(exams, "CS101")
    expected = {
        "E1": {"course_id": "CS101", "date": "2023-05-01"},
        "E3": {"course_id": "CS101", "date": "2023-05-03"}
    }
    assert result == expected

def test_get_exams_by_course_no_matches():
    exams = {
        "E1": {"course_id": "MATH101", "date": "2023-05-01"},
        "E2": {"course_id": "PHYS101", "date": "2023-05-02"}
    }
    result = get_exams_by_course(exams, "CS101")
    assert result == {}

def test_get_exams_by_course_empty_dict():
    exams = {}
    result = get_exams_by_course(exams, "CS101")
    assert result == {}

def test_get_exams_by_course_single_match():
    exams = {
        "E1": {"course_id": "CS101", "date": "2023-05-01"}
    }
    result = get_exams_by_course(exams, "CS101")
    expected = {
        "E1": {"course_id": "CS101", "date": "2023-05-01"}
    }
    assert result == expected

def test_get_exams_by_course_none_course_id():
    exams = {
        "E1": {"course_id": None, "date": "2023-05-01"},
        "E2": {"course_id": "CS101", "date": "2023-05-02"}
    }
    result = get_exams_by_course(exams, None)
    expected = {
        "E1": {"course_id": None, "date": "2023-05-01"}
    }
    assert result == expected
