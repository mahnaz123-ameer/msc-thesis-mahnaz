import pytest
from rating import get_average_rating


def _r(to_id, score, type_="driver"):
    return {"to_id": to_id, "score": score, "type": type_}


def test_average_for_driver():
    ratings = {"1": _r("D1", 5), "2": _r("D1", 4), "3": _r("D1", 3)}
    assert get_average_rating(ratings, "D1") == 4.0


def test_rounded():
    ratings = {"1": _r("D1", 5), "2": _r("D1", 4), "3": _r("D1", 4)}
    assert get_average_rating(ratings, "D1") == 4.33


def test_no_ratings_returns_default_five():
    assert get_average_rating({}, "D1") == 5.0


def test_ignores_other_users():
    ratings = {"1": _r("D1", 2), "2": _r("D2", 5)}
    assert get_average_rating(ratings, "D1") == 2.0


def test_filters_by_type():
    ratings = {"1": _r("U1", 1, "driver"), "2": _r("U1", 5, "rider")}
    assert get_average_rating(ratings, "U1", "driver") == 1.0
    assert get_average_rating(ratings, "U1", "rider") == 5.0


def test_rider_with_no_ratings():
    ratings = {"1": _r("U1", 3, "driver")}
    assert get_average_rating(ratings, "U1", "rider") == 5.0


def test_unknown_user_default():
    ratings = {"1": _r("D1", 2)}
    assert get_average_rating(ratings, "D9") == 5.0


def test_single_rating():
    assert get_average_rating({"1": _r("D1", 1)}, "D1") == 1.0


def test_missing_key_raises():
    with pytest.raises(KeyError):
        get_average_rating({"1": {"to_id": "D1", "type": "driver"}}, "D1")


def test_none_ratings_raises():
    with pytest.raises(AttributeError):
        get_average_rating(None, "D1")
