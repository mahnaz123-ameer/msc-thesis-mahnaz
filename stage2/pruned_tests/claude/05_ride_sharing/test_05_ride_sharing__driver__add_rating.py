import pytest
from driver import add_rating


def make():
    return {"d1": {"rating": []}}


def test_add_rating():
    drivers = make()
    assert add_rating(drivers, "d1", 5) == (True, "Rating added")
    assert drivers["d1"]["rating"] == [5]


@pytest.mark.parametrize("rating", [1, 5, 3.5])
def test_valid_ratings(rating):
    drivers = make()
    assert add_rating(drivers, "d1", rating)[0] is True
    assert drivers["d1"]["rating"] == [rating]


def test_appends_in_order():
    drivers = make()
    add_rating(drivers, "d1", 4)
    add_rating(drivers, "d1", 2)
    assert drivers["d1"]["rating"] == [4, 2]


def test_driver_not_found():
    assert add_rating({}, "d1", 5) == (False, "Driver not found")


@pytest.mark.parametrize("rating", [0, 0.9, 5.1, 10, -1])
def test_invalid_ratings(rating):
    drivers = make()
    assert add_rating(drivers, "d1", rating) == (False, "Rating must be 1-5")
    assert drivers["d1"]["rating"] == []


def test_non_numeric_rating_raises():
    with pytest.raises(TypeError):
        add_rating(make(), "d1", "5")


def test_missing_rating_list_raises():
    with pytest.raises(KeyError):
        add_rating({"d1": {}}, "d1", 5)
