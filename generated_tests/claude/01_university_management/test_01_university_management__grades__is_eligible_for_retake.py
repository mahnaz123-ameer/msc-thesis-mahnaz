import pytest
from grades import is_eligible_for_retake


def test_failed_with_retakes_left():
    assert is_eligible_for_retake(30, 2, 0) == (True, "Eligible for retake")


def test_failed_one_retake_left():
    assert is_eligible_for_retake(30, 2, 1) == (True, "Eligible for retake")


def test_passed_student():
    assert is_eligible_for_retake(60, 2, 0) == (False, "Student already passed")


def test_exactly_40_is_passed():
    assert is_eligible_for_retake(40, 2, 0) == (False, "Student already passed")


def test_just_below_40_eligible():
    assert is_eligible_for_retake(39.5, 2, 0) == (True, "Eligible for retake")


def test_max_retakes_reached():
    assert is_eligible_for_retake(30, 2, 2) == (False, "Maximum retakes reached")


def test_retakes_exceeded():
    assert is_eligible_for_retake(30, 2, 3) == (False, "Maximum retakes reached")


def test_zero_max_retakes():
    assert is_eligible_for_retake(10, 0, 0) == (False, "Maximum retakes reached")


def test_passed_checked_before_retakes():
    assert is_eligible_for_retake(80, 0, 10) == (False, "Student already passed")


def test_argument_order_max_then_count():
    # max_retakes=5, retake_count=1 -> eligible
    assert is_eligible_for_retake(20, 5, 1) == (True, "Eligible for retake")
    # max_retakes=1, retake_count=5 -> not eligible
    assert is_eligible_for_retake(20, 1, 5) == (False, "Maximum retakes reached")


def test_keyword_arguments():
    assert is_eligible_for_retake(marks=20, max_retakes=3, retake_count=3) == (False, "Maximum retakes reached")


def test_zero_marks_eligible():
    assert is_eligible_for_retake(0, 1, 0) == (True, "Eligible for retake")


def test_returns_tuple():
    result = is_eligible_for_retake(20, 1, 0)
    assert isinstance(result, tuple) and len(result) == 2


def test_missing_argument_raises_type_error():
    with pytest.raises(TypeError):
        is_eligible_for_retake(20, 1)


def test_none_marks_raises_type_error():
    with pytest.raises(TypeError):
        is_eligible_for_retake(None, 2, 0)


def test_string_retake_count_raises_type_error():
    with pytest.raises(TypeError):
        is_eligible_for_retake(20, 2, "0")
