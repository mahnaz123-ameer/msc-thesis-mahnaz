import pytest
from doctor import get_average_rating


def test_average_of_ratings():
    doctors = {"D1": {"rating": [4, 5]}}
    assert get_average_rating(doctors, "D1") == 4.5


def test_single_rating():
    assert get_average_rating({"D1": {"rating": [3]}}, "D1") == 3


def test_average_rounded_to_two_places():
    assert get_average_rating({"D1": {"rating": [5, 4, 4]}}, "D1") == 4.33


def test_average_rounded_up():
    assert get_average_rating({"D1": {"rating": [5, 5, 4]}}, "D1") == 4.67


def test_no_ratings_returns_zero():
    result = get_average_rating({"D1": {"rating": []}}, "D1")
    assert result == 0.0
    assert isinstance(result, float)


def test_doctor_not_found_returns_none():
    assert get_average_rating({"D1": {"rating": [5]}}, "D2") is None


def test_empty_doctors_returns_none():
    assert get_average_rating({}, "D1") is None


def test_all_same_ratings():
    assert get_average_rating({"D1": {"rating": [2, 2, 2, 2]}}, "D1") == 2


def test_does_not_modify_ratings():
    doctors = {"D1": {"rating": [1, 5]}}
    get_average_rating(doctors, "D1")
    assert doctors["D1"]["rating"] == [1, 5]


def test_missing_rating_key_raises():
    with pytest.raises(KeyError):
        get_average_rating({"D1": {"name": "A"}}, "D1")


def test_none_doctors_raises():
    with pytest.raises(TypeError):
        get_average_rating(None, "D1")
