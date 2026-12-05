import pytest
from rating import get_rating_breakdown


def _r(to_id, score, type_="driver"):
    return {"to_id": to_id, "score": score, "type": type_}


def test_breakdown_counts():
    ratings = {"1": _r("D1", 5), "2": _r("D1", 5), "3": _r("D1", 3), "4": _r("D1", 1)}
    assert get_rating_breakdown(ratings, "D1") == {1: 1, 2: 0, 3: 1, 4: 0, 5: 2}


def test_empty_ratings_all_zero():
    assert get_rating_breakdown({}, "D1") == {1: 0, 2: 0, 3: 0, 4: 0, 5: 0}


def test_ignores_other_users():
    ratings = {"1": _r("D1", 4), "2": _r("D2", 4)}
    assert get_rating_breakdown(ratings, "D1")[4] == 1


def test_filters_by_type():
    ratings = {"1": _r("U1", 2, "rider"), "2": _r("U1", 5, "driver")}
    assert get_rating_breakdown(ratings, "U1", "rider") == {1: 0, 2: 1, 3: 0, 4: 0, 5: 0}
    assert get_rating_breakdown(ratings, "U1") == {1: 0, 2: 0, 3: 0, 4: 0, 5: 1}


def test_keys_always_one_to_five():
    assert sorted(get_rating_breakdown({"1": _r("D1", 3)}, "D1")) == [1, 2, 3, 4, 5]


def test_total_matches_count():
    ratings = {str(i): _r("D1", (i % 5) + 1) for i in range(23)}
    assert sum(get_rating_breakdown(ratings, "D1").values()) == 23


def test_invalid_score_raises_keyerror():
    with pytest.raises(KeyError):
        get_rating_breakdown({"1": _r("D1", 6)}, "D1")


def test_float_score_raises_keyerror():
    with pytest.raises(KeyError):
        get_rating_breakdown({"1": _r("D1", 4.5)}, "D1")


def test_invalid_score_other_user_ignored():
    assert get_rating_breakdown({"1": _r("D2", 9)}, "D1") == {1: 0, 2: 0, 3: 0, 4: 0, 5: 0}


def test_none_ratings_raises():
    with pytest.raises(AttributeError):
        get_rating_breakdown(None, "D1")
