import pytest
from rating import should_suspend_for_rating


def test_below_min_ratings_required():
    # total_ratings is less than default min_ratings_required (10)
    # Should not suspend even if avg_rating is very low
    assert should_suspend_for_rating(1.0, 9) is False


def test_at_min_ratings_required_low_rating():
    # total_ratings equals min_ratings_required (10), avg_rating is below min_rating (3.0)
    # Should suspend
    assert should_suspend_for_rating(2.5, 10) is True


def test_at_min_ratings_required_acceptable_rating():
    # total_ratings equals min_ratings_required (10), avg_rating equals min_rating (3.0)
    # Should not suspend
    assert should_suspend_for_rating(3.0, 10) is False


def test_above_min_ratings_required_low_rating():
    # total_ratings > 10, avg_rating < 3.0
    # Should suspend
    assert should_suspend_for_rating(2.0, 50) is True


def test_above_min_ratings_required_high_rating():
    # total_ratings > 10, avg_rating >= 3.0
    # Should not suspend
    assert should_suspend_for_rating(4.5, 25) is False


def test_custom_min_rating():
    # Testing with a custom min_rating threshold (e.g., 4.0)
    assert should_suspend_for_rating(3.5, 15, min_rating=4.0) is True
    assert should_suspend_for_rating(4.2, 15, min_rating=4.0) is False


def test_custom_min_ratings_required():
    # Testing with a custom min_ratings_required threshold (e.g., 5)
    assert should_suspend_for_rating(2.0, 4, min_ratings_required=5) is False
    assert should_suspend_for_rating(2.0, 5, min_ratings_required=5) is True


def test_zero_ratings():
    # Edge case: zero ratings
    assert should_suspend_for_rating(0.0, 0) is False


def test_edge_case_rating_boundary():
    # Just below default threshold of 3.0 with enough ratings
    assert should_suspend_for_rating(2.999, 10) is True
    # Exactly at default threshold of 3.0 with enough ratings
    assert should_suspend_for_rating(3.0, 10) is False
