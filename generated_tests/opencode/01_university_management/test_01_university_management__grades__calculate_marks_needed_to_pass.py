import pytest

from grades import calculate_marks_needed_to_pass


def test_default_passing_percent_returns_remaining_marks():
    assert calculate_marks_needed_to_pass(30, 100) == pytest.approx(10.0)


def test_custom_passing_percent_returns_remaining_marks():
    assert calculate_marks_needed_to_pass(50, 200, 50) == pytest.approx(50.0)


def test_zero_current_marks_requires_full_passing_threshold():
    assert calculate_marks_needed_to_pass(0, 100) == pytest.approx(40.0)


def test_returns_zero_when_current_marks_equal_passing_threshold():
    assert calculate_marks_needed_to_pass(40, 100) == 0


def test_returns_zero_when_current_marks_above_passing_threshold():
    assert calculate_marks_needed_to_pass(75, 100) == 0


def test_returns_zero_when_current_marks_above_total_marks():
    assert calculate_marks_needed_to_pass(110, 100) == 0


def test_returns_zero_when_total_marks_is_zero():
    assert calculate_marks_needed_to_pass(0, 0) == 0


def test_zero_passing_percent_returns_zero():
    assert calculate_marks_needed_to_pass(25, 100, 0) == 0


def test_full_passing_percent_returns_marks_needed_for_full_total():
    assert calculate_marks_needed_to_pass(60, 100, 100) == pytest.approx(40.0)


def test_rounds_result_to_two_decimal_places():
    assert calculate_marks_needed_to_pass(5, 100, 33.333) == pytest.approx(28.33)


def test_very_small_positive_need_rounds_to_zero():
    assert calculate_marks_needed_to_pass(39.999, 100) == 0


def test_supports_fractional_marks():
    assert calculate_marks_needed_to_pass(10.25, 150.5, 40) == pytest.approx(49.95)


@pytest.mark.parametrize(
    "current_marks, total_marks, passing_percent",
    [
        (None, 100, 40),
        (30, None, 40),
        (30, 100, None),
        ("30", 100, 40),
        (30, "100", 40),
        (30, 100, "40"),
    ],
)
def test_non_numeric_inputs_raise_type_error(
    current_marks, total_marks, passing_percent
):
    with pytest.raises(TypeError):
        calculate_marks_needed_to_pass(current_marks, total_marks, passing_percent)
