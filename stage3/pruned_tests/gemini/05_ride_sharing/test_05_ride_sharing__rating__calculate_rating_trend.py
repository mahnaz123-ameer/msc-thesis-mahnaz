import pytest

from rating import calculate_rating_trend


def _make_ratings(scores, to_id="U1", user_type="driver", prefix="R"):
    return {
        f"{prefix}{i}": {"to_id": to_id, "type": user_type, "score": score}
        for i, score in enumerate(scores)
    }


def test_insufficient_data_when_fewer_than_ten_matching_ratings():
    ratings = _make_ratings([5.0] * 9, to_id="D1", user_type="driver")
    # Add extra ratings for another user or role that must not be counted
    ratings["EXTRA1"] = {"to_id": "D2", "type": "driver", "score": 5.0}
    ratings["EXTRA2"] = {"to_id": "D1", "type": "rider", "score": 5.0}

    assert calculate_rating_trend(ratings, "D1", "driver") == "insufficient_data"
    assert calculate_rating_trend({}, "D1", "driver") == "insufficient_data"


def test_improving_trend_when_recent_avg_exceeds_overall_by_more_than_threshold():
    # First 10 ratings: 2.0; next 10 ratings: 5.0 -> overall avg = 3.5, recent avg = 5.0 (+1.5 > 0.3)
    scores = [2.0] * 10 + [5.0] * 10
    ratings = _make_ratings(scores, to_id="D1", user_type="driver")

    assert calculate_rating_trend(ratings, "D1", "driver") == "improving"


def test_declining_trend_when_recent_avg_below_overall_by_more_than_threshold():
    # First 10 ratings: 5.0; next 10 ratings: 2.0 -> overall avg = 3.5, recent avg = 2.0 (-1.5 < -0.3)
    scores = [5.0] * 10 + [2.0] * 10
    ratings = _make_ratings(scores, to_id="D1", user_type="driver")

    assert calculate_rating_trend(ratings, "D1", "driver") == "declining"


def test_stable_trend_within_threshold_and_exact_ten_ratings_boundary():
    # Exactly 10 identical ratings -> overall_avg == recent_avg == 4.5
    exact_ten = _make_ratings([4.5] * 10, to_id="D1", user_type="driver")
    assert calculate_rating_trend(exact_ten, "D1", "driver") == "stable"

    # Moderate shift within [-0.3, +0.3]: 10 ratings of 4.0, then 10 ratings of 4.4
    # overall_avg = 4.2, recent_avg = 4.4 (+0.2 <= 0.3)
    moderate_up = _make_ratings([4.0] * 10 + [4.4] * 10, to_id="D1", user_type="driver")
    assert calculate_rating_trend(moderate_up, "D1", "driver") == "stable"


def test_default_user_type_is_driver():
    scores = [2.0] * 10 + [5.0] * 10
    ratings = _make_ratings(scores, to_id="D1", user_type="driver")

    assert calculate_rating_trend(ratings, "D1") == "improving"


def test_invalid_inputs_raise_expected_exceptions():
    with pytest.raises(AttributeError):
        calculate_rating_trend(None, "D1", "driver")  # type: ignore[arg-type]

    malformed = {"R1": {"to_id": "D1", "score": 5.0}}
    with pytest.raises(KeyError):
        calculate_rating_trend(malformed, "D1", "driver")

    non_numeric = _make_ratings(["bad"] * 10, to_id="D1", user_type="driver")
    with pytest.raises(TypeError):
        calculate_rating_trend(non_numeric, "D1", "driver")  # type: ignore[arg-type]
