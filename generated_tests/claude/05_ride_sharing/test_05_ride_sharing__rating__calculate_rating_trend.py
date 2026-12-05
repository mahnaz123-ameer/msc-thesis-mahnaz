import copy

import pytest

from rating import calculate_rating_trend


# ---------- Helpers ----------

def rating(score, to_id="U1", type_="driver", **extra):
    record = {"score": score, "to_id": to_id, "type": type_}
    record.update(extra)
    return record


def make_ratings(scores, to_id="U1", type_="driver", prefix="R"):
    """Build an insertion-ordered ratings dict for a single user."""
    return {f"{prefix}{i}": rating(s, to_id, type_) for i, s in enumerate(scores)}


# ---------- Insufficient data ----------

def test_empty_ratings_is_insufficient():
    assert calculate_rating_trend({}, "U1") == "insufficient_data"


def test_nine_ratings_is_insufficient():
    assert calculate_rating_trend(make_ratings([5] * 9), "U1") == "insufficient_data"


def test_one_rating_is_insufficient():
    assert calculate_rating_trend(make_ratings([3]), "U1") == "insufficient_data"


def test_unknown_user_is_insufficient():
    assert calculate_rating_trend(make_ratings([5] * 20), "U2") == "insufficient_data"


def test_ratings_of_other_type_do_not_count():
    ratings = make_ratings([5] * 9)
    ratings.update(make_ratings([5] * 5, type_="rider", prefix="X"))
    assert calculate_rating_trend(ratings, "U1") == "insufficient_data"


def test_ratings_for_other_users_do_not_count():
    ratings = make_ratings([5] * 9)
    ratings.update(make_ratings([5] * 20, to_id="U2", prefix="X"))
    assert calculate_rating_trend(ratings, "U1") == "insufficient_data"


def test_insufficient_data_does_not_sum_scores():
    ratings = make_ratings([None] * 9)
    assert calculate_rating_trend(ratings, "U1") == "insufficient_data"


# ---------- Exactly ten ratings ----------

def test_exactly_ten_ratings_is_stable():
    assert calculate_rating_trend(make_ratings([1, 5] * 5), "U1") == "stable"


def test_exactly_ten_identical_ratings_is_stable():
    assert calculate_rating_trend(make_ratings([4] * 10), "U1") == "stable"


# ---------- Normal cases ----------

def test_improving_trend():
    ratings = make_ratings([1] * 10 + [5] * 10)
    assert calculate_rating_trend(ratings, "U1") == "improving"


def test_declining_trend():
    ratings = make_ratings([5] * 10 + [1] * 10)
    assert calculate_rating_trend(ratings, "U1") == "declining"


def test_stable_trend_with_constant_scores():
    ratings = make_ratings([4] * 25)
    assert calculate_rating_trend(ratings, "U1") == "stable"


def test_stable_trend_with_small_change():
    # overall 4.25, recent 4.5 -> diff 0.25
    ratings = make_ratings([4] * 10 + [4] * 5 + [5] * 5)
    assert calculate_rating_trend(ratings, "U1") == "stable"


def test_stable_trend_with_small_decline():
    # overall 4.75, recent 4.5 -> diff -0.25
    ratings = make_ratings([5] * 10 + [4] * 5 + [5] * 5)
    assert calculate_rating_trend(ratings, "U1") == "stable"


def test_improving_just_above_threshold():
    # overall 4.35, recent 4.7 -> diff 0.35
    ratings = make_ratings([4] * 10 + [5] * 7 + [4] * 3)
    assert calculate_rating_trend(ratings, "U1") == "improving"


def test_declining_just_below_threshold():
    # overall 4.65, recent 4.3 -> diff -0.35
    ratings = make_ratings([5] * 10 + [4] * 7 + [5] * 3)
    assert calculate_rating_trend(ratings, "U1") == "declining"


def test_exactly_plus_threshold_is_stable():
    # overall 4.3, recent 4.6 -> diff exactly 0.3 (strict comparison)
    ratings = make_ratings([4] * 10 + [5] * 6 + [4] * 4)
    assert calculate_rating_trend(ratings, "U1") == "stable"


def test_exactly_minus_threshold_is_stable():
    # overall 4.7, recent 4.4 -> diff exactly -0.3 (strict comparison)
    ratings = make_ratings([5] * 10 + [4] * 6 + [5] * 4)
    assert calculate_rating_trend(ratings, "U1") == "stable"


def test_eleven_ratings_with_low_first_score_is_improving():
    # overall (1 + 50) / 11 ~ 4.636, recent 5.0 -> diff ~0.364
    ratings = make_ratings([1] + [5] * 10)
    assert calculate_rating_trend(ratings, "U1") == "improving"


def test_eleven_ratings_with_high_first_score_is_stable():
    # overall (5 + 40) / 11 ~ 4.09, recent 4.0 -> diff ~ -0.09
    ratings = make_ratings([5] + [4] * 10)
    assert calculate_rating_trend(ratings, "U1") == "stable"


def test_float_scores_are_supported():
    ratings = make_ratings([2.5] * 10 + [4.5] * 10)
    assert calculate_rating_trend(ratings, "U1") == "improving"


# ---------- Ordering ----------

def test_recent_means_last_inserted():
    # Same multiset of scores, different order -> different trend
    improving = make_ratings([1] * 10 + [5] * 10)
    declining = make_ratings([5] * 10 + [1] * 10)
    assert calculate_rating_trend(improving, "U1") == "improving"
    assert calculate_rating_trend(declining, "U1") == "declining"


def test_order_follows_dict_insertion_not_key_names():
    ratings = {}
    for i in range(10):
        ratings[f"Z{i}"] = rating(1)
    for i in range(10):
        ratings[f"A{i}"] = rating(5)
    assert calculate_rating_trend(ratings, "U1") == "improving"


def test_interleaved_other_ratings_do_not_affect_order():
    ratings = {}
    for i in range(10):
        ratings[f"a{i}"] = rating(1)
        ratings[f"x{i}"] = rating(5, to_id="U2")
    for i in range(10):
        ratings[f"b{i}"] = rating(5)
        ratings[f"y{i}"] = rating(1, type_="rider")
    assert calculate_rating_trend(ratings, "U1") == "improving"


# ---------- user_type handling ----------

def test_default_user_type_is_driver():
    ratings = make_ratings([1] * 10 + [5] * 10, type_="driver")
    assert calculate_rating_trend(ratings, "U1") == "improving"


def test_rider_type_ratings_need_explicit_type():
    ratings = make_ratings([1] * 10 + [5] * 10, type_="rider")
    assert calculate_rating_trend(ratings, "U1") == "insufficient_data"
    assert calculate_rating_trend(ratings, "U1", "rider") == "improving"
    assert calculate_rating_trend(ratings, "U1", user_type="rider") == "improving"


def test_driver_and_rider_ratings_are_evaluated_separately():
    ratings = make_ratings([1] * 10 + [5] * 10, type_="driver", prefix="D")
    ratings.update(make_ratings([5] * 10 + [1] * 10, type_="rider", prefix="R"))
    assert calculate_rating_trend(ratings, "U1", "driver") == "improving"
    assert calculate_rating_trend(ratings, "U1", "rider") == "declining"


def test_user_type_is_case_sensitive():
    ratings = make_ratings([4] * 10, type_="driver")
    assert calculate_rating_trend(ratings, "U1", "Driver") == "insufficient_data"


def test_user_id_type_must_match():
    ratings = make_ratings([4] * 10, to_id=101)
    assert calculate_rating_trend(ratings, 101) == "stable"
    assert calculate_rating_trend(ratings, "101") == "insufficient_data"


def test_extra_fields_are_ignored():
    ratings = {f"R{i}": rating(4, from_id="P1", comment="ok") for i in range(10)}
    assert calculate_rating_trend(ratings, "U1") == "stable"


# ---------- Return value & side effects ----------

@pytest.mark.parametrize(
    "scores",
    [[], [4] * 5, [4] * 10, [1] * 10 + [5] * 10, [5] * 10 + [1] * 10],
)
def test_result_is_one_of_known_values(scores):
    result = calculate_rating_trend(make_ratings(scores), "U1")
    assert result in {"insufficient_data", "improving", "declining", "stable"}


def test_does_not_modify_ratings():
    ratings = make_ratings([1] * 10 + [5] * 10)
    before = copy.deepcopy(ratings)
    calculate_rating_trend(ratings, "U1")
    assert ratings == before


# ---------- Invalid inputs ----------

def test_none_ratings_raises_attribute_error():
    with pytest.raises(AttributeError):
        calculate_rating_trend(None, "U1")


def test_list_ratings_raises_attribute_error():
    with pytest.raises(AttributeError):
        calculate_rating_trend([rating(5)] * 10, "U1")


def test_missing_to_id_raises_key_error():
    ratings = {"R0": {"score": 5, "type": "driver"}}
    with pytest.raises(KeyError):
        calculate_rating_trend(ratings, "U1")


def test_missing_type_raises_key_error_when_user_matches():
    ratings = {"R0": {"score": 5, "to_id": "U1"}}
    with pytest.raises(KeyError):
        calculate_rating_trend(ratings, "U1")


def test_missing_type_not_accessed_when_user_differs():
    ratings = {"R0": {"score": 5, "to_id": "U2"}}
    assert calculate_rating_trend(ratings, "U1") == "insufficient_data"


def test_missing_score_raises_key_error_when_matching():
    ratings = {"R0": {"to_id": "U1", "type": "driver"}}
    with pytest.raises(KeyError):
        calculate_rating_trend(ratings, "U1")


def test_none_rating_record_raises_type_error():
    with pytest.raises(TypeError):
        calculate_rating_trend({"R0": None}, "U1")


def test_none_scores_with_enough_ratings_raise_type_error():
    with pytest.raises(TypeError):
        calculate_rating_trend(make_ratings([None] * 10), "U1")


def test_string_scores_with_enough_ratings_raise_type_error():
    with pytest.raises(TypeError):
        calculate_rating_trend(make_ratings(["5"] * 10), "U1")


# ---------- Parametrized table ----------

@pytest.mark.parametrize(
    "scores, expected",
    [
        ([5] * 9, "insufficient_data"),
        ([5] * 10, "stable"),
        ([3] * 30, "stable"),
        ([1] * 10 + [5] * 10, "improving"),
        ([5] * 10 + [1] * 10, "declining"),
        ([4] * 10 + [5] * 7 + [4] * 3, "improving"),
        ([4] * 10 + [5] * 6 + [4] * 4, "stable"),
        ([5] * 10 + [4] * 7 + [5] * 3, "declining"),
        ([5] * 10 + [4] * 6 + [5] * 4, "stable"),
    ],
)
def test_trend_table(scores, expected):
    assert calculate_rating_trend(make_ratings(scores), "U1") == expected
