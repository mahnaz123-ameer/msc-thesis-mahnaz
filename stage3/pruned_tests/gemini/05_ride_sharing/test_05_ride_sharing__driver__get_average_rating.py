import pytest
from driver import get_average_rating


def test_get_average_rating_normal():
    drivers = {"D1": {"rating": [4, 5, 5]}}
    assert get_average_rating(drivers, "D1") == 4.67


def test_get_average_rating_exact():
    drivers = {"D1": {"rating": [4, 5]}}
    assert get_average_rating(drivers, "D1") == 4.5


def test_get_average_rating_empty_ratings_defaults_to_five():
    drivers = {"D1": {"rating": []}}
    assert get_average_rating(drivers, "D1") == 5.0


def test_get_average_rating_driver_not_found():
    assert get_average_rating({}, "D1") is None
    assert get_average_rating({"D2": {"rating": [5]}}, "D1") is None


def test_get_average_rating_invalid_drivers_raises():
    with pytest.raises(TypeError):
        get_average_rating(None, "D1")
