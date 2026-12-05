import pytest
from unittest.mock import patch
from examination import calculate_pass_rate


@patch("examination.get_exam_results")
def test_normal_case_mixed_results(mock_get_results):
    # 3 passed, 2 failed out of 5 students (default passing_marks = 40)
    mock_get_results.return_value = {
        "student1": 85,
        "student2": 40,
        "student3": 39,
        "student4": 60,
        "student5": 20,
    }
    # 3/5 passed = 60.0%
    rate = calculate_pass_rate({}, "MATH101")
    assert rate == 60.0


@patch("examination.get_exam_results")
def test_all_passed(mock_get_results):
    mock_get_results.return_value = {
        "student1": 50,
        "student2": 100,
        "student3": 40,
    }
    rate = calculate_pass_rate({}, "MATH101")
    assert rate == 100.0


@patch("examination.get_exam_results")
def test_all_failed(mock_get_results):
    mock_get_results.return_value = {
        "student1": 0,
        "student2": 39,
        "student3": 15,
    }
    rate = calculate_pass_rate({}, "MATH101")
    assert rate == 0.0


@patch("examination.get_exam_results")
def test_custom_passing_marks(mock_get_results):
    mock_get_results.return_value = {
        "student1": 55,
        "student2": 70,
        "student3": 45,
    }
    # Passing mark is 60, so only student2 passed (1/3 = 33.33%)
    rate = calculate_pass_rate({}, "MATH101", passing_marks=60)
    assert rate == 33.33


@patch("examination.get_exam_results")
def test_edge_case_empty_results(mock_get_results):
    mock_get_results.return_value = {}
    rate = calculate_pass_rate({}, "MATH101")
    assert rate == 0.0


@patch("examination.get_exam_results")
def test_edge_case_none_results(mock_get_results):
    mock_get_results.return_value = None
    rate = calculate_pass_rate({}, "MATH101")
    assert rate == 0.0


@patch("examination.get_exam_results")
def test_rounding_precision(mock_get_results):
    # 1 passed out of 3 = 33.333333... -> should round to 33.33
    mock_get_results.return_value = {
        "student1": 50,
        "student2": 30,
        "student3": 20,
    }
    rate = calculate_pass_rate({}, "MATH101")
    assert rate == 33.33
