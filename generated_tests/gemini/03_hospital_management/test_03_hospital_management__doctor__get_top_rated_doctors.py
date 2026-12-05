import pytest
from doctor import get_top_rated_doctors


def test_default_top_five():
    doctors = {
        "D1": {"rating": [3]},
        "D2": {"rating": [5]},
        "D3": {"rating": [4]},
        "D4": {"rating": [2]},
        "D5": {"rating": [4, 5]},
        "D6": {"rating": [1]},
    }
    result = get_top_rated_doctors(doctors)
    assert result == [
        ("D2", 5.0),
        ("D5", 4.5),
        ("D3", 4.0),
        ("D1", 3.0),
        ("D4", 2.0),
    ]


def test_custom_top_n():
    doctors = {
        "D1": {"rating": [3]},
        "D2": {"rating": [5]},
        "D3": {"rating": [4]},
    }
    assert get_top_rated_doctors(doctors, top_n=2) == [("D2", 5.0), ("D3", 4.0)]


def test_fewer_doctors_than_top_n():
    doctors = {
        "D1": {"rating": [3]},
        "D2": {"rating": [5]},
    }
    assert get_top_rated_doctors(doctors, top_n=5) == [("D2", 5.0), ("D1", 3.0)]


def test_empty_doctors():
    assert get_top_rated_doctors({}) == []


def test_top_n_zero():
    doctors = {"D1": {"rating": [5]}}
    assert get_top_rated_doctors(doctors, top_n=0) == []


def test_doctors_with_empty_ratings():
    doctors = {
        "D1": {"rating": []},
        "D2": {"rating": [4]},
    }
    assert get_top_rated_doctors(doctors, top_n=2) == [("D2", 4.0), ("D1", 0.0)]


def test_tie_ratings_preserve_order():
    doctors = {
        "D1": {"rating": [4]},
        "D2": {"rating": [4]},
        "D3": {"rating": [5]},
    }
    assert get_top_rated_doctors(doctors, top_n=3) == [
        ("D3", 5.0),
        ("D1", 4.0),
        ("D2", 4.0),
    ]


def test_invalid_doctors_none_raises():
    with pytest.raises(TypeError):
        get_top_rated_doctors(None)


def test_invalid_top_n_string_raises():
    doctors = {"D1": {"rating": [5]}}
    with pytest.raises(TypeError):
        get_top_rated_doctors(doctors, top_n="2")
