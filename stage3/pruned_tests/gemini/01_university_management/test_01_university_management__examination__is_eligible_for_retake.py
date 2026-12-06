from examination import is_eligible_for_retake
import pytest


def test_passed_exam_not_eligible():
    # Marks >= 40 means the student passed, regardless of retake count
    eligible, message = is_eligible_for_retake(marks=40, retake_count=0)
    assert eligible is False
    assert message == "Student already passed"

    eligible, message = is_eligible_for_retake(marks=85, retake_count=2)
    assert eligible is False
    assert message == "Student already passed"


def test_failed_exam_with_retakes_available():
    # Marks < 40 and retake_count < max_retakes
    eligible, message = is_eligible_for_retake(marks=39, retake_count=0)
    assert eligible is True
    assert message == "Eligible for retake"

    eligible, message = is_eligible_for_retake(marks=10, retake_count=1, max_retakes=2)
    assert eligible is True
    assert message == "Eligible for retake"


def test_max_retakes_exhausted():
    # Marks < 40 but retake_count >= max_retakes
    eligible, message = is_eligible_for_retake(marks=25, retake_count=2, max_retakes=2)
    assert eligible is False
    assert message == "Maximum retakes exhausted"

    eligible, message = is_eligible_for_retake(marks=0, retake_count=3, max_retakes=2)
    assert eligible is False
    assert message == "Maximum retakes exhausted"


def test_custom_max_retakes():
    # Test with a non-default max_retakes value
    eligible, message = is_eligible_for_retake(marks=30, retake_count=4, max_retakes=5)
    assert eligible is True
    assert message == "Eligible for retake"

    eligible, message = is_eligible_for_retake(marks=30, retake_count=5, max_retakes=5)
    assert eligible is False
    assert message == "Maximum retakes exhausted"


def test_boundary_values():
    # Exactly at the passing threshold
    eligible, message = is_eligible_for_retake(marks=40, retake_count=0)
    assert eligible is False

    # Exactly below the passing threshold
    eligible, message = is_eligible_for_retake(marks=39, retake_count=0)
    assert eligible is True
