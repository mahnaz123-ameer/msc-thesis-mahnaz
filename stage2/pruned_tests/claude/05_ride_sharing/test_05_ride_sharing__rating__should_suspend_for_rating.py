import pytest
from rating import should_suspend_for_rating


def test_low_rating_enough_ratings_suspends():
    assert should_suspend_for_rating(2.5, 20) is True


def test_good_rating_enough_ratings_not_suspended():
    assert should_suspend_for_rating(4.5, 50) is False


def test_low_rating_too_few_ratings_not_suspended():
    assert should_suspend_for_rating(1.0, 5) is False


def test_exactly_min_ratings_required_is_evaluated():
    assert should_suspend_for_rating(2.0, 10) is True


def test_one_below_min_ratings_required_not_suspended():
    assert should_suspend_for_rating(2.0, 9) is False


def test_rating_equal_to_min_rating_not_suspended():
    assert should_suspend_for_rating(3.0, 100) is False


def test_rating_just_below_min_rating_suspended():
    assert should_suspend_for_rating(2.99, 100) is True


def test_zero_ratings_not_suspended():
    assert should_suspend_for_rating(0, 0) is False


def test_custom_min_rating():
    assert should_suspend_for_rating(3.5, 10, min_rating=4.0) is True
    assert should_suspend_for_rating(4.0, 10, min_rating=4.0) is False


def test_custom_min_ratings_required():
    assert should_suspend_for_rating(2.0, 3, min_ratings_required=3) is True
    assert should_suspend_for_rating(2.0, 2, min_ratings_required=3) is False


def test_zero_min_ratings_required():
    assert should_suspend_for_rating(1.0, 0, min_ratings_required=0) is True


def test_negative_total_ratings_not_suspended():
    assert should_suspend_for_rating(1.0, -5) is False


def test_none_total_ratings_raises_type_error():
    with pytest.raises(TypeError):
        should_suspend_for_rating(2.0, None)


def test_none_avg_rating_with_enough_ratings_raises_type_error():
    with pytest.raises(TypeError):
        should_suspend_for_rating(None, 20)


def test_none_avg_rating_with_few_ratings_returns_false():
    assert should_suspend_for_rating(None, 1) is False


def test_string_avg_rating_raises_type_error():
    with pytest.raises(TypeError):
        should_suspend_for_rating("2.0", 20)
