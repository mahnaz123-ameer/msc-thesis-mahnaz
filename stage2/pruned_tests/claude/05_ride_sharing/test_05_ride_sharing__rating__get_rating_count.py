import pytest
from rating import get_rating_count


def _r(to_id, type_="driver"):
    return {"to_id": to_id, "type": type_, "score": 5}


def test_counts_driver_ratings():
    ratings = {"1": _r("D1"), "2": _r("D1"), "3": _r("D2")}
    assert get_rating_count(ratings, "D1") == 2


def test_zero_when_none():
    assert get_rating_count({"1": _r("D2")}, "D1") == 0


def test_empty_ratings():
    assert get_rating_count({}, "D1") == 0


def test_filters_by_type():
    ratings = {"1": _r("U1", "rider"), "2": _r("U1", "driver"), "3": _r("U1", "rider")}
    assert get_rating_count(ratings, "U1", "rider") == 2
    assert get_rating_count(ratings, "U1", "driver") == 1


def test_unknown_type():
    assert get_rating_count({"1": _r("U1")}, "U1", "admin") == 0


def test_returns_int():
    assert isinstance(get_rating_count({"1": _r("D1")}, "D1"), int)


def test_many():
    ratings = {str(i): _r("D1") for i in range(100)}
    assert get_rating_count(ratings, "D1") == 100


def test_missing_to_id_raises():
    with pytest.raises(KeyError):
        get_rating_count({"1": {"type": "driver"}}, "D1")


def test_none_ratings_raises():
    with pytest.raises(AttributeError):
        get_rating_count(None, "D1")
