import pytest
from rating import apply_rating_penalty


def test_apply_rating_penalty_initial_and_accumulate():
    drivers = {"D1": {"name": "Alice"}, "D2": {"penalty_points": 2}}
    ok1, msg1 = apply_rating_penalty(drivers, "D1", 3)
    assert ok1 is True
    assert msg1 == "Penalty of 3 applied"
    assert drivers["D1"]["penalty_points"] == 3

    ok2, msg2 = apply_rating_penalty(drivers, "D2", 5)
    assert ok2 is True
    assert msg2 == "Penalty of 5 applied"
    assert drivers["D2"]["penalty_points"] == 7


def test_apply_rating_penalty_driver_not_found():
    ok, msg = apply_rating_penalty({}, "D1", 2)
    assert ok is False
    assert msg == "Driver not found"


@pytest.mark.parametrize("pts", [0, -1, -10])
def test_apply_rating_penalty_invalid_points(pts):
    drivers = {"D1": {"penalty_points": 1}}
    ok, msg = apply_rating_penalty(drivers, "D1", pts)
    assert ok is False
    assert msg == "Invalid penalty"
    assert drivers["D1"]["penalty_points"] == 1


def test_apply_rating_penalty_invalid_type_raises():
    with pytest.raises(TypeError):
        apply_rating_penalty({"D1": {}}, "D1", None)
