import pytest
from rating import get_recent_ratings


def _r(to_id, score=5, type_="driver"):
    return {"to_id": to_id, "type": type_, "score": score}


def test_returns_all_when_fewer_than_n():
    ratings = {"a": _r("D1"), "b": _r("D1")}
    result = get_recent_ratings(ratings, "D1")
    assert [rid for rid, _ in result] == ["a", "b"]


def test_returns_last_n():
    ratings = {f"r{i}": _r("D1", score=(i % 5) + 1) for i in range(15)}
    result = get_recent_ratings(ratings, "D1")
    assert len(result) == 10
    assert [rid for rid, _ in result] == [f"r{i}" for i in range(5, 15)]


def test_custom_last_n():
    ratings = {f"r{i}": _r("D1") for i in range(5)}
    result = get_recent_ratings(ratings, "D1", last_n=2)
    assert [rid for rid, _ in result] == ["r3", "r4"]


def test_tuples_contain_record():
    rec = _r("D1")
    result = get_recent_ratings({"x": rec}, "D1")
    assert result == [("x", rec)]


def test_filters_user_and_type():
    ratings = {"a": _r("D1"), "b": _r("D2"), "c": _r("D1", type_="rider")}
    assert get_recent_ratings(ratings, "D1") == [("a", ratings["a"])]
    assert get_recent_ratings(ratings, "D1", "rider") == [("c", ratings["c"])]


def test_empty_ratings():
    assert get_recent_ratings({}, "D1") == []


def test_no_matching_user():
    assert get_recent_ratings({"a": _r("D2")}, "D1") == []


def test_last_n_zero_returns_all():
    # [-0:] slice returns whole list
    ratings = {"a": _r("D1"), "b": _r("D1")}
    assert len(get_recent_ratings(ratings, "D1", last_n=0)) == 2


def test_last_n_larger_than_list():
    ratings = {"a": _r("D1")}
    assert len(get_recent_ratings(ratings, "D1", last_n=100)) == 1


def test_negative_last_n():
    ratings = {f"r{i}": _r("D1") for i in range(5)}
    result = get_recent_ratings(ratings, "D1", last_n=-2)
    assert [rid for rid, _ in result] == ["r2", "r3", "r4"]


def test_none_last_n_returns_all():
    ratings = {f"r{i}": _r("D1") for i in range(3)}
    # -None is a TypeError
    with pytest.raises(TypeError):
        get_recent_ratings(ratings, "D1", last_n=None)


def test_none_ratings_raises():
    with pytest.raises(AttributeError):
        get_recent_ratings(None, "D1")
