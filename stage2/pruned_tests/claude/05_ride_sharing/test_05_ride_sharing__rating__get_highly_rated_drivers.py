import pytest
from rating import get_highly_rated_drivers


def _make(driver_id, scores, start=0, type_="driver"):
    return {f"{driver_id}-{type_}-{start + i}": {"to_id": driver_id, "type": type_, "score": s}
            for i, s in enumerate(scores)}


def test_driver_meets_criteria():
    ratings = _make("D1", [5] * 20)
    assert get_highly_rated_drivers(ratings, {"D1": {}}) == [("D1", 5.0, 20)]


def test_insufficient_rides_excluded():
    ratings = _make("D1", [5] * 19)
    assert get_highly_rated_drivers(ratings, {"D1": {}}) == []


def test_low_rating_excluded():
    ratings = _make("D1", [4] * 25)
    assert get_highly_rated_drivers(ratings, {"D1": {}}) == []


def test_exact_min_rating_included():
    ratings = _make("D1", [5, 4] * 10)
    assert get_highly_rated_drivers(ratings, {"D1": {}}) == [("D1", 4.5, 20)]


def test_sorted_by_rating_desc():
    ratings = {}
    ratings.update(_make("D1", [5, 4] * 10))
    ratings.update(_make("D2", [5] * 20))
    result = get_highly_rated_drivers(ratings, {"D1": {}, "D2": {}})
    assert [r[0] for r in result] == ["D2", "D1"]


def test_driver_without_ratings_excluded_by_default():
    assert get_highly_rated_drivers({}, {"D1": {}}) == []


def test_driver_without_ratings_included_when_min_rides_zero():
    assert get_highly_rated_drivers({}, {"D1": {}}, min_rides=0) == [("D1", 5.0, 0)]


def test_custom_thresholds():
    ratings = _make("D1", [4, 4, 4])
    assert get_highly_rated_drivers(ratings, {"D1": {}}, min_rating=4.0, min_rides=3) == [("D1", 4.0, 3)]


def test_rider_ratings_ignored():
    ratings = _make("D1", [5] * 20, type_="rider")
    assert get_highly_rated_drivers(ratings, {"D1": {}}) == []


def test_drivers_not_in_dict_ignored():
    ratings = _make("D9", [5] * 30)
    assert get_highly_rated_drivers(ratings, {"D1": {}}) == []


def test_empty_drivers():
    assert get_highly_rated_drivers(_make("D1", [5] * 20), {}) == []


def test_drivers_can_be_list():
    ratings = _make("D1", [5] * 20)
    assert get_highly_rated_drivers(ratings, ["D1"]) == [("D1", 5.0, 20)]


def test_none_ratings_raises():
    with pytest.raises(AttributeError):
        get_highly_rated_drivers(None, {"D1": {}})
