import pytest
from grades import calculate_sgpa


def test_empty_list_returns_zero():
    assert calculate_sgpa([]) == 0.0


def test_none_courses_returns_zero():
    assert calculate_sgpa(None) == 0.0


def test_perfect_marks_give_max_gpa():
    assert calculate_sgpa([(100, 3), (95, 4)]) == 4.0


def test_failing_marks_give_zero_gpa():
    assert calculate_sgpa([(10, 3), (20, 2)]) == 0.0


def test_single_course_equals_its_grade_point():
    a = calculate_sgpa([(100, 3)])
    b = calculate_sgpa([(100, 1)])
    assert a == b


def test_same_marks_any_credits_same_result():
    assert calculate_sgpa([(70, 3), (70, 4)]) == calculate_sgpa([(70, 1)])


def test_result_between_min_and_max():
    result = calculate_sgpa([(85, 3), (70, 4), (60, 2)])
    assert 0.0 <= result <= 4.0


def test_weighted_by_credits():
    low_heavy = calculate_sgpa([(100, 1), (10, 5)])
    high_heavy = calculate_sgpa([(100, 5), (10, 1)])
    assert high_heavy > low_heavy


def test_mixed_pass_fail_weighted():
    # 4.0 * 3 + 0.0 * 1 = 12 / 4 = 3.0
    assert calculate_sgpa([(100, 3), (0, 1)]) == 3.0


def test_rounded_to_two_decimals():
    result = calculate_sgpa([(100, 1), (0, 2)])
    assert result == 1.33


def test_higher_marks_not_lower_gpa():
    assert calculate_sgpa([(90, 3)]) >= calculate_sgpa([(60, 3)])


def test_zero_credits_returns_none():
    assert calculate_sgpa([(80, 0)]) is None


def test_negative_credits_returns_none():
    assert calculate_sgpa([(80, 3), (70, -1)]) is None


def test_invalid_marks_above_100_returns_none():
    assert calculate_sgpa([(150, 3)]) is None


def test_invalid_negative_marks_returns_none():
    assert calculate_sgpa([(-5, 3)]) is None


def test_return_type_float():
    assert isinstance(calculate_sgpa([(100, 3), (0, 1)]), float)


def test_malformed_course_tuple_raises_value_error():
    with pytest.raises((ValueError, TypeError)):
        calculate_sgpa([(80,)])


def test_string_credits_raises_type_error():
    with pytest.raises(TypeError):
        calculate_sgpa([(80, "3")])
