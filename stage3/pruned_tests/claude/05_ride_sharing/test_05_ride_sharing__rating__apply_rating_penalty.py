import pytest
from rating import apply_rating_penalty


def test_apply_penalty_new():
    drivers = {"D1": {}}
    assert apply_rating_penalty(drivers, "D1", 3) == (True, "Penalty of 3 applied")
    assert drivers["D1"]["penalty_points"] == 3


def test_apply_penalty_accumulates():
    drivers = {"D1": {"penalty_points": 2}}
    apply_rating_penalty(drivers, "D1", 5)
    assert drivers["D1"]["penalty_points"] == 7


def test_driver_not_found():
    assert apply_rating_penalty({}, "D1", 3) == (False, "Driver not found")


def test_zero_penalty_invalid():
    drivers = {"D1": {}}
    assert apply_rating_penalty(drivers, "D1", 0) == (False, "Invalid penalty")
    assert "penalty_points" not in drivers["D1"]


def test_negative_penalty_invalid():
    drivers = {"D1": {"penalty_points": 4}}
    assert apply_rating_penalty(drivers, "D1", -1) == (False, "Invalid penalty")
    assert drivers["D1"]["penalty_points"] == 4


def test_not_found_checked_first():
    assert apply_rating_penalty({}, "D1", -1) == (False, "Driver not found")


def test_float_penalty():
    drivers = {"D1": {}}
    ok, msg = apply_rating_penalty(drivers, "D1", 0.5)
    assert ok is True
    assert msg == "Penalty of 0.5 applied"


def test_other_fields_preserved():
    drivers = {"D1": {"name": "Ann"}}
    apply_rating_penalty(drivers, "D1", 1)
    assert drivers["D1"]["name"] == "Ann"


def test_none_penalty_raises():
    with pytest.raises(TypeError):
        apply_rating_penalty({"D1": {}}, "D1", None)


def test_none_drivers_raises():
    with pytest.raises(TypeError):
        apply_rating_penalty(None, "D1", 1)
