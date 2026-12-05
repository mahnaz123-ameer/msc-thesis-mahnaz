import pytest

from grades import calculate_pass_rate


def test_empty_list_returns_zero():
    assert calculate_pass_rate([]) == 0.0


def test_empty_tuple_returns_zero():
    assert calculate_pass_rate(()) == 0.0


def test_none_returns_zero():
    assert calculate_pass_rate(None) == 0.0


def test_all_students_pass_returns_100():
    assert calculate_pass_rate([40, 55, 70, 100]) == 100.0


def test_all_students_fail_returns_zero():
    assert calculate_pass_rate([0, 20, 39, 39.99]) == 0.0


def test_single_passing_student():
    assert calculate_pass_rate([40]) == 100.0


def test_single_failing_student():
    assert calculate_pass_rate([39]) == 0.0


def test_pass_mark_boundary_counts_as_pass():
    assert calculate_pass_rate([40, 0]) == 50.0


def test_just_below_pass_mark_counts_as_fail():
    assert calculate_pass_rate([39.99, 100]) == 50.0


def test_mixed_results():
    assert calculate_pass_rate([100, 75, 40, 39, 0]) == 60.0


def test_result_rounded_to_two_decimals():
    assert calculate_pass_rate([40, 0, 0]) == 33.33


def test_two_thirds_rounded_to_two_decimals():
    assert calculate_pass_rate([40, 40, 0]) == 66.67


def test_float_marks():
    assert calculate_pass_rate([39.5, 40.5, 80.0, 10.0]) == 50.0


def test_negative_marks_are_treated_as_failures():
    assert calculate_pass_rate([-10, -1, 50]) == 33.33


def test_marks_above_100_are_treated_as_passes():
    assert calculate_pass_rate([100, 150]) == 100.0


def test_does_not_modify_input_list():
    marks = [40, 39, 80]
    calculate_pass_rate(marks)
    assert marks == [40, 39, 80]


def test_accepts_tuple_of_marks():
    assert calculate_pass_rate((40, 50, 30)) == 66.67


def test_returns_float_type():
    assert isinstance(calculate_pass_rate([40, 50]), float)
    assert isinstance(calculate_pass_rate([]), float)


@pytest.mark.parametrize(
    "invalid_marks",
    [
        [None],
        [40, "50"],
        ["40", "50"],
    ],
)
def test_raises_type_error_for_non_numeric_marks(invalid_marks):
    with pytest.raises(TypeError):
        calculate_pass_rate(invalid_marks)


@pytest.mark.parametrize("invalid_input", [50, 3.14, object()])
def test_raises_type_error_for_non_iterable_input(invalid_input):
    with pytest.raises(TypeError):
        calculate_pass_rate(invalid_input)


def test_raises_type_error_for_generator_input():
    with pytest.raises(TypeError):
        calculate_pass_rate(mark for mark in [40, 50])
