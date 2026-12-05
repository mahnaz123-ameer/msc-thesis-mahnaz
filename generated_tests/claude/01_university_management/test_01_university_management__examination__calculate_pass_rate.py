import pytest
from examination import calculate_pass_rate


def make_exams(results):
    return {
        "E1": {"course_id": "CS101", "date": "2024-05-01", "room": "R1", "results": results}
    }


def test_all_passed():
    exams = make_exams({"S1": 50, "S2": 80, "S3": 100})
    assert calculate_pass_rate(exams, "E1") == 100.0


def test_none_passed():
    exams = make_exams({"S1": 10, "S2": 39})
    assert calculate_pass_rate(exams, "E1") == 0.0


def test_half_passed():
    exams = make_exams({"S1": 40, "S2": 39})
    assert calculate_pass_rate(exams, "E1") == 50.0


def test_boundary_mark_counts_as_pass():
    exams = make_exams({"S1": 40})
    assert calculate_pass_rate(exams, "E1") == 100.0


def test_just_below_boundary_fails():
    exams = make_exams({"S1": 39.99})
    assert calculate_pass_rate(exams, "E1") == 0.0


def test_rounding_to_two_decimals():
    exams = make_exams({"S1": 50, "S2": 20, "S3": 10})
    assert calculate_pass_rate(exams, "E1") == 33.33


def test_rounding_two_thirds():
    exams = make_exams({"S1": 50, "S2": 60, "S3": 10})
    assert calculate_pass_rate(exams, "E1") == 66.67


def test_custom_passing_marks():
    exams = make_exams({"S1": 50, "S2": 60, "S3": 70, "S4": 80})
    assert calculate_pass_rate(exams, "E1", passing_marks=65) == 50.0


def test_passing_marks_zero_all_pass():
    exams = make_exams({"S1": 0, "S2": 5})
    assert calculate_pass_rate(exams, "E1", passing_marks=0) == 100.0


def test_empty_results_returns_zero():
    exams = make_exams({})
    assert calculate_pass_rate(exams, "E1") == 0.0


def test_unknown_exam_returns_zero():
    exams = make_exams({"S1": 90})
    assert calculate_pass_rate(exams, "NOPE") == 0.0


def test_empty_exams_returns_zero():
    assert calculate_pass_rate({}, "E1") == 0.0


def test_return_type_is_float():
    exams = make_exams({"S1": 90, "S2": 10})
    assert isinstance(calculate_pass_rate(exams, "E1"), float)


def test_does_not_modify_exams():
    results = {"S1": 90, "S2": 10}
    exams = make_exams(dict(results))
    calculate_pass_rate(exams, "E1")
    assert exams["E1"]["results"] == results


def test_non_numeric_mark_raises_type_error():
    exams = make_exams({"S1": "ninety"})
    with pytest.raises(TypeError):
        calculate_pass_rate(exams, "E1")


def test_none_passing_marks_raises_type_error():
    exams = make_exams({"S1": 50})
    with pytest.raises(TypeError):
        calculate_pass_rate(exams, "E1", passing_marks=None)
