import pytest
from doctor import get_average_rating


def test_multiple_ratings_rounded():
    doctors = {"D1": {"rating": [4, 5, 4]}}
    assert get_average_rating(doctors, "D1") == 4.33


def test_single_rating():
    doctors = {"D1": {"rating": [5]}}
    assert get_average_rating(doctors, "D1") == 5.0


def test_exact_half_rating():
    doctors = {"D1": {"rating": [4, 5]}}
    assert get_average_rating(doctors, "D1") == 4.5


def test_float_ratings():
    doctors = {"D1": {"rating": [4.25, 4.75, 4.5]}}
    assert get_average_rating(doctors, "D1") == 4.5


def test_empty_ratings_returns_zero():
    doctors = {"D1": {"rating": []}}
    assert get_average_rating(doctors, "D1") == 0.0


def test_none_ratings_returns_zero():
    doctors = {"D1": {"rating": None}}
    assert get_average_rating(doctors, "D1") == 0.0


def test_doctor_not_found_returns_none():
    doctors = {"D1": {"rating": [5]}}
    assert get_average_rating(doctors, "D999") is None


def test_empty_doctors_returns_none():
    assert get_average_rating({}, "D1") is None


def test_invalid_doctors_none_raises():
    with pytest.raises(TypeError):
        get_average_rating(None, "D1")


def test_missing_rating_key_raises():
    doctors = {"D1": {"name": "Dr. Alice"}}
    with pytest.raises(KeyError):
        get_average_rating(doctors, "D1")


def test_non_numeric_rating_raises():
    doctors = {"D1": {"rating": ["good"]}}
    with pytest.raises(TypeError):
        get_average_rating(doctors, "D1")
