import pytest
from grades import calculate_marks_needed_to_pass


def test_needs_more_marks():
    assert calculate_marks_needed_to_pass(20, 100) == 20


def test_already_passed_returns_zero():
    assert calculate_marks_needed_to_pass(60, 100) == 0


def test_exactly_at_passing_returns_zero():
    assert calculate_marks_needed_to_pass(40, 100) == 0


def test_zero_current_marks():
    assert calculate_marks_needed_to_pass(0, 100) == 40


def test_custom_passing_percent():
    assert calculate_marks_needed_to_pass(30, 100, passing_percent=50) == 20


def test_non_hundred_total():
    assert calculate_marks_needed_to_pass(10, 50) == 10


def test_fractional_result_rounded():
    assert calculate_marks_needed_to_pass(10, 33) == pytest.approx(3.2)


def test_rounding_to_two_decimals():
    assert calculate_marks_needed_to_pass(0, 1, passing_percent=33.333) == 0.33


def test_zero_total_marks_returns_zero():
    assert calculate_marks_needed_to_pass(0, 0) == 0


def test_zero_passing_percent_returns_zero():
    assert calculate_marks_needed_to_pass(0, 100, passing_percent=0) == 0


def test_negative_current_marks_increase_needed():
    assert calculate_marks_needed_to_pass(-10, 100) == 50


def test_result_never_negative():
    assert calculate_marks_needed_to_pass(1000, 100) >= 0


def test_none_current_marks_raises():
    with pytest.raises(TypeError):
        calculate_marks_needed_to_pass(None, 100)


def test_string_total_marks_raises():
    with pytest.raises(TypeError):
        calculate_marks_needed_to_pass(20, "100")
