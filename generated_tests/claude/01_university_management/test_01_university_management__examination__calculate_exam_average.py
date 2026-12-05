import pytest
from examination import calculate_exam_average


@pytest.fixture
def exams():
    return {
        "E1": {"course_id": "CS101", "results": {"S1": 80, "S2": 70, "S3": 90}},
        "E2": {"course_id": "MA101", "results": {"S1": 50, "S2": 55}},
        "E3": {"course_id": "PH101", "results": {"S1": 100}},
        "E4": {"course_id": "EN101", "results": {}},
        "E5": {"course_id": "CH101", "results": {"S1": 70, "S2": 70, "S3": 71}},
    }


def test_average_of_three_results(exams):
    assert calculate_exam_average(exams, "E1") == 80.0


def test_average_with_decimal(exams):
    assert calculate_exam_average(exams, "E2") == 52.5


def test_single_result(exams):
    assert calculate_exam_average(exams, "E3") == 100.0


def test_average_is_rounded_to_two_decimals(exams):
    assert calculate_exam_average(exams, "E5") == 70.33


def test_all_zero_marks():
    exams = {"E": {"results": {"S1": 0, "S2": 0}}}
    assert calculate_exam_average(exams, "E") == 0.0


def test_float_marks():
    exams = {"E": {"results": {"S1": 45.5, "S2": 54.5}}}
    assert calculate_exam_average(exams, "E") == 50.0


def test_exam_with_no_results_returns_zero(exams):
    assert calculate_exam_average(exams, "E4") == 0.0


def test_unknown_exam_returns_zero(exams):
    assert calculate_exam_average(exams, "E999") == 0.0


def test_empty_exams_returns_zero():
    assert calculate_exam_average({}, "E1") == 0.0


def test_does_not_modify_results(exams):
    calculate_exam_average(exams, "E1")
    assert exams["E1"]["results"] == {"S1": 80, "S2": 70, "S3": 90}


def test_non_numeric_marks_raise():
    exams = {"E": {"results": {"S1": "A", "S2": "B"}}}
    with pytest.raises(TypeError):
        calculate_exam_average(exams, "E")


def test_none_exams_raises():
    with pytest.raises(TypeError):
        calculate_exam_average(None, "E1")
