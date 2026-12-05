import pytest
from examination import is_eligible_for_retake


def test_failed_with_no_retakes_is_eligible():
    assert is_eligible_for_retake(30, 0) == (True, "Eligible for retake")


def test_failed_with_one_retake_is_eligible():
    assert is_eligible_for_retake(20, 1) == (True, "Eligible for retake")


def test_passed_student_not_eligible():
    assert is_eligible_for_retake(75, 0) == (False, "Student already passed")


def test_exact_pass_mark_not_eligible():
    assert is_eligible_for_retake(40, 0) == (False, "Student already passed")


def test_just_below_pass_mark_eligible():
    assert is_eligible_for_retake(39.9, 0) == (True, "Eligible for retake")


def test_max_retakes_reached():
    assert is_eligible_for_retake(10, 2) == (False, "Maximum retakes exhausted")


def test_retakes_exceeded():
    assert is_eligible_for_retake(10, 5) == (False, "Maximum retakes exhausted")


def test_passed_message_takes_priority_over_retakes():
    assert is_eligible_for_retake(90, 10) == (False, "Student already passed")


def test_custom_max_retakes_allows_more():
    assert is_eligible_for_retake(10, 3, max_retakes=5) == (True, "Eligible for retake")


def test_custom_max_retakes_zero():
    assert is_eligible_for_retake(10, 0, max_retakes=0) == (False, "Maximum retakes exhausted")


def test_zero_marks_eligible():
    assert is_eligible_for_retake(0, 0) == (True, "Eligible for retake")


def test_negative_marks_eligible():
    assert is_eligible_for_retake(-5, 0) == (True, "Eligible for retake")


def test_negative_retake_count_eligible():
    assert is_eligible_for_retake(10, -1) == (True, "Eligible for retake")


def test_returns_tuple():
    result = is_eligible_for_retake(10, 0)
    assert isinstance(result, tuple) and len(result) == 2


def test_none_marks_raises_type_error():
    with pytest.raises(TypeError):
        is_eligible_for_retake(None, 0)


def test_string_marks_raises_type_error():
    with pytest.raises(TypeError):
        is_eligible_for_retake("30", 0)


def test_none_retake_count_raises_type_error():
    with pytest.raises(TypeError):
        is_eligible_for_retake(10, None)
