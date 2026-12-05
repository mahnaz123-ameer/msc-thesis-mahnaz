import pytest
from driver import add_earning


def _make_drivers():
    return {
        "D1": {"total_earnings": 0, "balance": 0, "total_rides": 0},
        "D2": {"total_earnings": 100.0, "balance": 40.0, "total_rides": 2},
    }


def test_add_earning_normal():
    drivers = _make_drivers()
    ok, msg = add_earning(drivers, "D1", 150)
    assert ok is True
    assert msg == "Earning of 150 added"
    assert drivers["D1"]["total_earnings"] == 150
    assert drivers["D1"]["balance"] == 150
    assert drivers["D1"]["total_rides"] == 1


def test_add_earning_accumulates_multiple_calls():
    drivers = _make_drivers()
    add_earning(drivers, "D2", 50.5)
    ok, _ = add_earning(drivers, "D2", 25.25)
    assert ok is True
    assert drivers["D2"]["total_earnings"] == pytest.approx(175.75)
    assert drivers["D2"]["balance"] == pytest.approx(115.75)
    assert drivers["D2"]["total_rides"] == 4


def test_add_earning_small_positive_float():
    drivers = _make_drivers()
    ok, msg = add_earning(drivers, "D1", 0.01)
    assert ok is True
    assert msg == "Earning of 0.01 added"
    assert drivers["D1"]["balance"] == pytest.approx(0.01)


def test_add_earning_driver_not_found():
    drivers = _make_drivers()
    ok, msg = add_earning(drivers, "D999", 100)
    assert ok is False
    assert msg == "Driver not found"


def test_add_earning_zero_amount():
    drivers = _make_drivers()
    ok, msg = add_earning(drivers, "D1", 0)
    assert ok is False
    assert msg == "Invalid amount"
    assert drivers["D1"]["total_rides"] == 0


def test_add_earning_negative_amount():
    drivers = _make_drivers()
    ok, msg = add_earning(drivers, "D1", -50)
    assert ok is False
    assert msg == "Invalid amount"
    assert drivers["D1"]["balance"] == 0


def test_add_earning_invalid_type_raises():
    drivers = _make_drivers()
    with pytest.raises(TypeError):
        add_earning(drivers, "D1", None)
