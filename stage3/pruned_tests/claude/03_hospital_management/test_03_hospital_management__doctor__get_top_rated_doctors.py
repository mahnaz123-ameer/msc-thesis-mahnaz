import pytest
from doctor import get_top_rated_doctors


def make_doctors():
    return {
        "D1": {"rating": [3, 3]},
        "D2": {"rating": [5, 5]},
        "D3": {"rating": [4]},
        "D4": {"rating": []},
        "D5": {"rating": [1, 2]},
        "D6": {"rating": [4, 5]},
    }


def test_default_returns_top_five_sorted():
    result = get_top_rated_doctors(make_doctors())
    assert len(result) == 5
    assert [d for d, _ in result] == ["D2", "D6", "D3", "D1", "D5"]


def test_returns_tuples_of_id_and_average():
    result = get_top_rated_doctors(make_doctors(), 2)
    assert result == [("D2", 5), ("D6", 4.5)]


def test_top_one():
    assert get_top_rated_doctors(make_doctors(), 1) == [("D2", 5)]


def test_top_n_larger_than_doctors_returns_all():
    result = get_top_rated_doctors(make_doctors(), 100)
    assert len(result) == 6
    assert result[-1] == ("D4", 0.0)


def test_top_zero_returns_empty():
    assert get_top_rated_doctors(make_doctors(), 0) == []


def test_empty_doctors():
    assert get_top_rated_doctors({}) == []


def test_unrated_doctors_ranked_last():
    doctors = {"D1": {"rating": []}, "D2": {"rating": [1]}}
    assert [d for d, _ in get_top_rated_doctors(doctors)] == ["D2", "D1"]


def test_ties_preserve_insertion_order():
    doctors = {"A": {"rating": [4]}, "B": {"rating": [4]}, "C": {"rating": [4]}}
    assert [d for d, _ in get_top_rated_doctors(doctors)] == ["A", "B", "C"]


def test_sorted_descending():
    result = get_top_rated_doctors(make_doctors(), 6)
    scores = [s for _, s in result]
    assert scores == sorted(scores, reverse=True)


def test_negative_top_n_slices_from_end():
    result = get_top_rated_doctors(make_doctors(), -1)
    assert len(result) == 5
    assert ("D4", 0.0) not in result


def test_missing_rating_key_raises():
    with pytest.raises(KeyError):
        get_top_rated_doctors({"D1": {"name": "A"}})


def test_none_top_n_returns_all():
    assert len(get_top_rated_doctors(make_doctors(), None)) == 6
