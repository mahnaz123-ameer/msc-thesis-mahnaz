import pytest
from doctor import add_rating


def make_doctors():
    return {"D1": {"name": "Dr. A", "rating": []},
            "D2": {"name": "Dr. B", "rating": [4, 5]}}


def test_add_valid_rating():
    doctors = make_doctors()
    assert add_rating(doctors, "D1", 4) == (True, "Rating added")
    assert doctors["D1"]["rating"] == [4]


def test_append_to_existing_ratings():
    doctors = make_doctors()
    add_rating(doctors, "D2", 3)
    assert doctors["D2"]["rating"] == [4, 5, 3]


def test_minimum_rating_boundary():
    doctors = make_doctors()
    assert add_rating(doctors, "D1", 1) == (True, "Rating added")


def test_maximum_rating_boundary():
    doctors = make_doctors()
    assert add_rating(doctors, "D1", 5) == (True, "Rating added")


def test_float_rating_within_range():
    doctors = make_doctors()
    assert add_rating(doctors, "D1", 3.5)[0] is True
    assert doctors["D1"]["rating"] == [3.5]


def test_rating_below_range():
    doctors = make_doctors()
    assert add_rating(doctors, "D1", 0) == (False, "Rating must be between 1 and 5")
    assert doctors["D1"]["rating"] == []


def test_rating_above_range():
    doctors = make_doctors()
    assert add_rating(doctors, "D1", 6) == (False, "Rating must be between 1 and 5")


def test_negative_rating():
    assert add_rating(make_doctors(), "D1", -3)[0] is False


def test_doctor_not_found():
    assert add_rating(make_doctors(), "D99", 4) == (False, "Doctor not found")


def test_doctor_not_found_checked_before_rating():
    assert add_rating({}, "D1", 100) == (False, "Doctor not found")


def test_other_doctor_unaffected():
    doctors = make_doctors()
    add_rating(doctors, "D1", 5)
    assert doctors["D2"]["rating"] == [4, 5]


def test_string_rating_raises_type_error():
    with pytest.raises(TypeError):
        add_rating(make_doctors(), "D1", "5")


def test_missing_rating_key_raises_key_error():
    with pytest.raises(KeyError):
        add_rating({"D1": {"name": "x"}}, "D1", 3)
