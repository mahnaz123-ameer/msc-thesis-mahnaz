import pytest
from driver import add_rating


def _make_drivers():
    return {"D1": {"rating": []}, "D2": {"rating": [4]}}


def test_add_rating_normal():
    drivers = _make_drivers()
    ok, msg = add_rating(drivers, "D1", 5)
    assert ok is True
    assert msg == "Rating added"
    assert drivers["D1"]["rating"] == [5]


def test_add_rating_boundary_min_and_max():
    drivers = _make_drivers()
    ok1, _ = add_rating(drivers, "D1", 1)
    ok2, _ = add_rating(drivers, "D1", 5)
    assert ok1 is True
    assert ok2 is True
    assert drivers["D1"]["rating"] == [1, 5]


def test_add_rating_float_within_range():
    drivers = _make_drivers()
    ok, _ = add_rating(drivers, "D2", 4.5)
    assert ok is True
    assert drivers["D2"]["rating"] == [4, 4.5]


def test_add_rating_driver_not_found():
    drivers = _make_drivers()
    ok, msg = add_rating(drivers, "UNKNOWN", 4)
    assert ok is False
    assert msg == "Driver not found"


@pytest.mark.parametrize("bad_rating", [0, -1, 0.99, 5.01, 6])
def test_add_rating_out_of_range(bad_rating):
    drivers = _make_drivers()
    ok, msg = add_rating(drivers, "D1", bad_rating)
    assert ok is False
    assert msg == "Rating must be 1-5"
    assert drivers["D1"]["rating"] == []


def test_add_rating_invalid_type_raises():
    drivers = _make_drivers()
    with pytest.raises(TypeError):
        add_rating(drivers, "D1", "5")
