import pytest
from grades import calculate_pass_rate


def test_all_passed():
    assert calculate_pass_rate([50, 60, 70, 80]) == 100.0


def test_none_passed():
    assert calculate_pass_rate([10, 20, 30]) == 0.0


def test_half_passed():
    assert calculate_pass_rate([30, 50, 20, 90]) == 50.0


def test_rate_rounded_to_two_decimals():
    assert calculate_pass_rate([50, 60, 10]) == 66.67


def test_boundary_mark_forty_counts_as_pass():
    assert calculate_pass_rate([40, 39]) == 50.0


def test_single_passing_mark():
    assert calculate_pass_rate([100]) == 100.0


def test_single_failing_mark():
    assert calculate_pass_rate([0]) == 0.0


def test_empty_list_returns_zero():
    assert calculate_pass_rate([]) == 0.0


def test_none_returns_zero():
    assert calculate_pass_rate(None) == 0.0


def test_result_within_range():
    rate = calculate_pass_rate([10, 45, 70, 35, 90])
    assert 0.0 <= rate <= 100.0
    assert rate == 60.0


def test_does_not_modify_input():
    marks = [50, 20]
    calculate_pass_rate(marks)
    assert marks == [50, 20]


def test_non_numeric_marks_raise():
    with pytest.raises(TypeError):
        calculate_pass_rate(["A", "B"])
