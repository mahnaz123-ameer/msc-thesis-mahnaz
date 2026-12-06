import pytest
from doctor import add_rating


def test_add_valid_rating():
    doctors = {"D001": {"rating": []}}
    ok, msg = add_rating(doctors, "D001", 4)
    assert ok is True
    assert msg == "Rating added"
    assert doctors["D001"]["rating"] == [4]


def test_add_multiple_ratings():
    doctors = {"D001": {"rating": [5]}}
    ok, msg = add_rating(doctors, "D001", 3.5)
    assert ok is True
    assert msg == "Rating added"
    assert doctors["D001"]["rating"] == [5, 3.5]


def test_boundary_ratings():
    doctors = {"D001": {"rating": []}}
    assert add_rating(doctors, "D001", 1) == (True, "Rating added")
    assert add_rating(doctors, "D001", 5) == (True, "Rating added")
    assert doctors["D001"]["rating"] == [1, 5]


def test_doctor_not_found():
    doctors = {}
    ok, msg = add_rating(doctors, "D999", 4)
    assert ok is False
    assert msg == "Doctor not found"


def test_rating_below_minimum():
    doctors = {"D001": {"rating": []}}
    assert add_rating(doctors, "D001", 0) == (False, "Rating must be between 1 and 5")
    assert add_rating(doctors, "D001", -2) == (False, "Rating must be between 1 and 5")
    assert doctors["D001"]["rating"] == []


def test_rating_above_maximum():
    doctors = {"D001": {"rating": []}}
    assert add_rating(doctors, "D001", 6) == (False, "Rating must be between 1 and 5")
    assert add_rating(doctors, "D001", 5.1) == (False, "Rating must be between 1 and 5")
    assert doctors["D001"]["rating"] == []


def test_invalid_rating_type_raises():
    doctors = {"D001": {"rating": []}}
    with pytest.raises(TypeError):
        add_rating(doctors, "D001", "5")
