import pytest
from grades import is_eligible_for_retake


def test_passed_exam_not_eligible():
    """Test that a student who passed (marks >= 40) is not eligible, regardless of retake count."""
    eligible, reason = is_eligible_for_retake(marks=40, max_retakes=2, retake_count=0)
    assert eligible is False
    assert reason == "Student already passed"

    eligible, reason = is_eligible_for_retake(marks=85, max_retakes=3, retake_count=3)
    assert eligible is False
    assert reason == "Student already passed"


def test_max_retakes_reached_not_eligible():
    """Test that a student who failed (marks < 40) but reached or exceeded max retakes is not eligible."""
    eligible, reason = is_eligible_for_retake(marks=35, max_retakes=2, retake_count=2)
    assert eligible is False
    assert reason == "Maximum retakes reached"

    eligible, reason = is_eligible_for_retake(marks=10, max_retakes=1, retake_count=5)
    assert eligible is False
    assert reason == "Maximum retakes reached"


def test_eligible_for_retake():
    """Test that a student who failed and has retakes remaining is eligible."""
    eligible, reason = is_eligible_for_retake(marks=39, max_retakes=3, retake_count=0)
    assert eligible is True
    assert reason == "Eligible for retake"

    eligible, reason = is_eligible_for_retake(marks=0, max_retakes=3, retake_count=2)
    assert eligible is True
    assert reason == "Eligible for retake"


def test_boundary_conditions():
    """Test precise boundary values for marks and retake counts."""
    # Marks exactly at 40 (passing threshold)
    eligible, reason = is_eligible_for_retake(marks=40, max_retakes=2, retake_count=1)
    assert eligible is False
    assert reason == "Student already passed"

    # Marks just below 40 (failing)
    eligible, reason = is_eligible_for_retake(marks=39, max_retakes=2, retake_count=1)
    assert eligible is True
    assert reason == "Eligible for retake"

    # Retake count exactly equal to max_retakes
    eligible, reason = is_eligible_for_retake(marks=30, max_retakes=2, retake_count=2)
    assert eligible is False
    assert reason == "Maximum retakes reached"

    # Retake count one less than max_retakes
    eligible, reason = is_eligible_for_retake(marks=30, max_retakes=2, retake_count=1)
    assert eligible is True
    assert reason == "Eligible for retake"
