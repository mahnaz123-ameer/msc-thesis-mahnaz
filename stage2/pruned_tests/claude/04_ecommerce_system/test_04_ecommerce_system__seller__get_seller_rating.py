import pytest
from seller import get_seller_rating


def test_average_rating():
    assert get_seller_rating({"s1": {"rating": [5, 3]}}, "s1") == 4.0


def test_rounded_average():
    assert get_seller_rating({"s1": {"rating": [5, 5, 4]}}, "s1") == 4.67


def test_single_rating():
    assert get_seller_rating({"s1": {"rating": [1]}}, "s1") == 1.0


def test_no_ratings_returns_zero():
    result = get_seller_rating({"s1": {"rating": []}}, "s1")
    assert result == 0.0
    assert isinstance(result, float)


def test_unknown_seller_returns_none():
    assert get_seller_rating({}, "s1") is None


def test_ratings_not_modified():
    sellers = {"s1": {"rating": [2, 4]}}
    get_seller_rating(sellers, "s1")
    assert sellers["s1"]["rating"] == [2, 4]


def test_missing_rating_key_raises():
    with pytest.raises(KeyError):
        get_seller_rating({"s1": {}}, "s1")


def test_non_numeric_ratings_raise():
    with pytest.raises(TypeError):
        get_seller_rating({"s1": {"rating": ["5"]}}, "s1")
