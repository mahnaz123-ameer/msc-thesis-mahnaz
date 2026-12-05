import pytest
from rider import add_loyalty_points


def make_riders():
    return {"u1": {"name": "Alice", "loyalty_points": 10}}


def test_add_points():
    riders = make_riders()
    assert add_loyalty_points(riders, "u1", 5) == (True, "5 points added")
    assert riders["u1"]["loyalty_points"] == 15


def test_add_points_accumulates():
    riders = make_riders()
    add_loyalty_points(riders, "u1", 5)
    add_loyalty_points(riders, "u1", 20)
    assert riders["u1"]["loyalty_points"] == 35


def test_add_one_point():
    riders = make_riders()
    assert add_loyalty_points(riders, "u1", 1) == (True, "1 points added")
    assert riders["u1"]["loyalty_points"] == 11


def test_large_points():
    riders = make_riders()
    add_loyalty_points(riders, "u1", 10**6)
    assert riders["u1"]["loyalty_points"] == 10**6 + 10


def test_rider_not_found():
    riders = make_riders()
    assert add_loyalty_points(riders, "u2", 5) == (False, "Rider not found")
    assert riders["u1"]["loyalty_points"] == 10


def test_zero_points_invalid():
    riders = make_riders()
    assert add_loyalty_points(riders, "u1", 0) == (False, "Invalid points")
    assert riders["u1"]["loyalty_points"] == 10


def test_negative_points_invalid():
    riders = make_riders()
    assert add_loyalty_points(riders, "u1", -5) == (False, "Invalid points")
    assert riders["u1"]["loyalty_points"] == 10


def test_not_found_checked_first():
    assert add_loyalty_points({}, "u1", -5) == (False, "Rider not found")


def test_string_points_raises():
    with pytest.raises(TypeError):
        add_loyalty_points(make_riders(), "u1", "5")


def test_missing_loyalty_key_raises():
    with pytest.raises(KeyError):
        add_loyalty_points({"u1": {}}, "u1", 5)
