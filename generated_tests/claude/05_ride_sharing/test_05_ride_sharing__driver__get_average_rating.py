import pytest
from driver import get_average_rating


def test_average_of_ratings():
    drivers = {"D1": {"rating": [4, 5, 3]}}
    assert get_average_rating(drivers, "D1") == 4.0


def test_rounded_two_decimals():
    drivers = {"D1": {"rating": [5, 4, 4]}}
    assert get_average_rating(drivers, "D1") == 4.33


def test_single_rating():
    assert get_average_rating({"D1": {"rating": [3]}}, "D1") == 3.0


def test_empty_ratings_default_five():
    assert get_average_rating({"D1": {"rating": []}}, "D1") == 5.0


def test_none_ratings_default_five():
    assert get_average_rating({"D1": {"rating": None}}, "D1") == 5.0


def test_unknown_driver_returns_none():
    assert get_average_rating({"D1": {"rating": [5]}}, "D2") is None


def test_empty_drivers():
    assert get_average_rating({}, "D1") is None


def test_float_ratings():
    assert get_average_rating({"D1": {"rating": [4.5, 4.75]}}, "D1") == 4.62 or \
        get_average_rating({"D1": {"rating": [4.5, 4.75]}}, "D1") == 4.63


def test_does_not_mutate():
    drivers = {"D1": {"rating": [1, 2]}}
    get_average_rating(drivers, "D1")
    assert drivers == {"D1": {"rating": [1, 2]}}


def test_missing_rating_key_raises():
    with pytest.raises(KeyError):
        get_average_rating({"D1": {}}, "D1")


def test_non_numeric_ratings_raise():
    with pytest.raises(TypeError):
        get_average_rating({"D1": {"rating": ["a", "b"]}}, "D1")
