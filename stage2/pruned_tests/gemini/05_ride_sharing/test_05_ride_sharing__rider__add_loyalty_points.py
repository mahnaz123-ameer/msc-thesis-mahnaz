import pytest
from rider import add_loyalty_points


def test_add_loyalty_points_normal():
    riders = {"U1": {"loyalty_points": 10}}
    ok, msg = add_loyalty_points(riders, "U1", 25)
    assert ok is True
    assert msg == "25 points added"
    assert riders["U1"]["loyalty_points"] == 35


def test_add_loyalty_points_rider_not_found():
    ok, msg = add_loyalty_points({}, "U1", 10)
    assert ok is False
    assert msg == "Rider not found"


@pytest.mark.parametrize("pts", [0, -1, -50])
def test_add_loyalty_points_invalid_points(pts):
    riders = {"U1": {"loyalty_points": 10}}
    ok, msg = add_loyalty_points(riders, "U1", pts)
    assert ok is False
    assert msg == "Invalid points"
    assert riders["U1"]["loyalty_points"] == 10


def test_add_loyalty_points_invalid_type_raises():
    with pytest.raises(TypeError):
        add_loyalty_points({"U1": {"loyalty_points": 0}}, "U1", None)
