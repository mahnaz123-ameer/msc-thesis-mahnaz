import pytest
from grades import calculate_cgpa


def test_empty_list_returns_zero():
    assert calculate_cgpa([]) == 0.0


def test_none_returns_zero():
    assert calculate_cgpa(None) == 0.0


def test_single_semester_perfect():
    assert calculate_cgpa([[(100, 3), (95, 4)]]) == 4.0


def test_multiple_semesters_all_failing():
    assert calculate_cgpa([[(10, 3)], [(20, 4)]]) == 0.0


def test_combines_courses_weighted_by_credits():
    # 4.0*3 + 0.0*1 = 12 / 4 = 3.0
    assert calculate_cgpa([[(100, 3)], [(0, 1)]]) == 3.0


def test_not_simple_average_of_semesters():
    # semester GPAs 4.0 and 0.0 but credits 1 vs 3 -> 1.0
    assert calculate_cgpa([[(100, 1)], [(0, 3)]]) == 1.0


def test_split_across_semesters_equals_single_semester():
    courses = [(85, 3), (70, 4), (60, 2), (90, 3)]
    assert calculate_cgpa([courses[:2], courses[2:]]) == calculate_cgpa([courses])


def test_all_empty_semesters_returns_zero():
    assert calculate_cgpa([[], []]) == 0.0


def test_some_empty_semesters_ignored():
    assert calculate_cgpa([[], [(100, 3)], []]) == 4.0


def test_rounded_to_two_decimals():
    assert calculate_cgpa([[(100, 1)], [(0, 2)]]) == 1.33


def test_result_in_valid_range():
    result = calculate_cgpa([[(85, 3), (70, 4)], [(60, 2), (45, 3)]])
    assert 0.0 <= result <= 4.0


def test_invalid_credits_returns_none():
    assert calculate_cgpa([[(80, 3)], [(70, 0)]]) is None


def test_invalid_marks_returns_none():
    assert calculate_cgpa([[(80, 3)], [(120, 3)]]) is None


def test_semester_not_iterable_raises_type_error():
    with pytest.raises(TypeError):
        calculate_cgpa([5])


def test_malformed_course_raises_error():
    with pytest.raises((ValueError, TypeError)):
        calculate_cgpa([[(80, 3, 1)]])
