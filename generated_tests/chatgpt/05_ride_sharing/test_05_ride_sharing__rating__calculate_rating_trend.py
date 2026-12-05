import pytest
from rating import calculate_rating_trend


def make_ratings(scores, user_id="user1", user_type="driver"):
    return {
        f"rating{i}": {
            "score": score,
            "to_id": user_id,
            "type": user_type,
        }
        for i, score in enumerate(scores)
    }


def test_returns_insufficient_data_with_no_ratings():
    assert calculate_rating_trend({}, "user1") == "insufficient_data"


def test_returns_insufficient_data_with_fewer_than_ten_ratings():
    ratings = make_ratings([5, 4, 5, 3, 4, 5, 4, 5, 3])

    assert calculate_rating_trend(ratings, "user1") == "insufficient_data"


def test_returns_insufficient_data_with_exactly_nine_ratings():
    ratings = make_ratings([5] * 9)

    assert calculate_rating_trend(ratings, "user1") == "insufficient_data"


def test_returns_stable_with_exactly_ten_identical_ratings():
    ratings = make_ratings([4] * 10)

    assert calculate_rating_trend(ratings, "user1") == "stable"


def test_returns_stable_when_recent_average_equals_overall_average():
    ratings = make_ratings([3, 4, 5, 2, 4, 3, 5, 4, 2, 3, 4, 5])

    assert calculate_rating_trend(ratings, "user1") == "stable"


def test_returns_improving_when_recent_average_is_above_threshold():
    ratings = make_ratings([1] * 10 + [5] * 10)

    assert calculate_rating_trend(ratings, "user1") == "improving"


def test_returns_declining_when_recent_average_is_below_threshold():
    ratings = make_ratings([5] * 10 + [1] * 10)

    assert calculate_rating_trend(ratings, "user1") == "declining"


def test_returns_stable_when_recent_average_is_exactly_0_3_above_overall():
    ratings = make_ratings([3] * 10 + [3.3] * 10)

    assert calculate_rating_trend(ratings, "user1") == "stable"


def test_returns_stable_when_recent_average_is_exactly_0_3_below_overall():
    ratings = make_ratings([3.3] * 10 + [3] * 10)

    assert calculate_rating_trend(ratings, "user1") == "stable"


def test_returns_improving_when_recent_average_exceeds_0_3_threshold():
    ratings = make_ratings([3] * 10 + [3.31] * 10)

    assert calculate_rating_trend(ratings, "user1") == "improving"


def test_returns_declining_when_recent_average_is_below_0_3_threshold():
    ratings = make_ratings([3.31] * 10 + [3] * 10)

    assert calculate_rating_trend(ratings, "user1") == "declining"


def test_uses_only_ratings_for_requested_user():
    ratings = make_ratings([1] * 10)
    other_user_ratings = make_ratings([5] * 10, user_id="user2")
    ratings.update(other_user_ratings)

    assert calculate_rating_trend(ratings, "user1") == "stable"


def test_ignores_ratings_for_other_user_types():
    ratings = make_ratings([1] * 10, user_type="rider")
    driver_ratings = make_ratings([5] * 10, user_type="driver")
    ratings.update(driver_ratings)

    assert calculate_rating_trend(ratings, "user1", "rider") == "stable"


def test_uses_driver_as_default_user_type():
    ratings = make_ratings([5] * 10, user_type="driver")

    assert calculate_rating_trend(ratings, "user1") == "stable"


def test_calculates_trend_for_rider():
    ratings = make_ratings([1] * 10 + [5] * 10, user_type="rider")

    assert calculate_rating_trend(ratings, "user1", "rider") == "improving"


def test_returns_insufficient_data_when_only_other_users_have_ratings():
    ratings = make_ratings([5] * 10, user_id="user2")

    assert calculate_rating_trend(ratings, "user1") == "insufficient_data"


def test_uses_insertion_order_to_determine_recent_ratings():
    ratings = make_ratings([1] * 10 + [5] * 10)

    assert calculate_rating_trend(ratings, "user1") == "improving"


def test_recent_ratings_are_the_last_ten_matching_ratings():
    ratings = make_ratings([1] * 10 + [5] * 10)
    ratings["unrelated"] = {
        "score": 1,
        "to_id": "user2",
        "type": "driver",
    }

    assert calculate_rating_trend(ratings, "user1") == "improving"


def test_returns_stable_when_all_ratings_are_zero():
    ratings = make_ratings([0] * 10)

    assert calculate_rating_trend(ratings, "user1") == "stable"


def test_returns_stable_when_all_ratings_are_maximum():
    ratings = make_ratings([5] * 10)

    assert calculate_rating_trend(ratings, "user1") == "stable"


def test_handles_float_rating_scores():
    ratings = make_ratings([2.5] * 10 + [4.5] * 10)

    assert calculate_rating_trend(ratings, "user1") == "improving"


def test_handles_integer_rating_scores():
    ratings = make_ratings([5] * 10 + [1] * 10)

    assert calculate_rating_trend(ratings, "user1") == "declining"


def test_returns_insufficient_data_for_none_ratings():
    with pytest.raises(AttributeError):
        calculate_rating_trend(None, "user1")


def test_returns_insufficient_data_for_non_dictionary_ratings():
    with pytest.raises(AttributeError):
        calculate_rating_trend([], "user1")


def test_raises_key_error_when_score_is_missing():
    ratings = {
        f"rating{i}": {"to_id": "user1", "type": "driver"}
        for i in range(10)
    }

    with pytest.raises(KeyError):
        calculate_rating_trend(ratings, "user1")


def test_raises_key_error_when_to_id_is_missing():
    ratings = {
        f"rating{i}": {"score": 5, "type": "driver"}
        for i in range(10)
    }

    with pytest.raises(KeyError):
        calculate_rating_trend(ratings, "user1")


def test_raises_key_error_when_type_is_missing():
    ratings = {
        f"rating{i}": {"score": 5, "to_id": "user1"}
        for i in range(10)
    }

    with pytest.raises(KeyError):
        calculate_rating_trend(ratings, "user1")


def test_raises_type_error_for_non_numeric_score():
    ratings = make_ratings([5] * 9 + ["invalid"])

    with pytest.raises(TypeError):
        calculate_rating_trend(ratings, "user1")


def test_raises_type_error_for_none_score():
    ratings = make_ratings([5] * 9 + [None])

    with pytest.raises(TypeError):
        calculate_rating_trend(ratings, "user1")


def test_returns_insufficient_data_when_user_id_is_none():
    ratings = make_ratings([5] * 10)

    assert calculate_rating_trend(ratings, None) == "insufficient_data"


def test_returns_insufficient_data_when_user_type_does_not_match():
    ratings = make_ratings([5] * 10, user_type="driver")

    assert calculate_rating_trend(ratings, "user1", "passenger") == "insufficient_data"
