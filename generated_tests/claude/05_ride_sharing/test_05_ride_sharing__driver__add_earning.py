import pytest
from driver import add_earning


def make():
    return {"d1": {"total_earnings": 1000, "balance": 200, "total_rides": 10}}


def test_add_earning():
    drivers = make()
    assert add_earning(drivers, "d1", 150) == (True, "Earning of 150 added")
    assert drivers["d1"] == {"total_earnings": 1150, "balance": 350, "total_rides": 11}


def test_float_amount():
    drivers = make()
    assert add_earning(drivers, "d1", 99.5) == (True, "Earning of 99.5 added")
    assert drivers["d1"]["balance"] == 299.5


def test_multiple_earnings_increment_rides():
    drivers = make()
    add_earning(drivers, "d1", 10)
    add_earning(drivers, "d1", 20)
    assert drivers["d1"]["total_rides"] == 12
    assert drivers["d1"]["total_earnings"] == 1030


def test_driver_not_found():
    assert add_earning({}, "d1", 100) == (False, "Driver not found")


def test_zero_amount():
    drivers = make()
    assert add_earning(drivers, "d1", 0) == (False, "Invalid amount")
    assert drivers == make()


def test_negative_amount():
    drivers = make()
    assert add_earning(drivers, "d1", -50) == (False, "Invalid amount")
    assert drivers == make()


def test_not_found_checked_first():
    assert add_earning({}, "d1", -1) == (False, "Driver not found")


def test_non_numeric_amount_raises():
    with pytest.raises(TypeError):
        add_earning(make(), "d1", "100")


def test_missing_field_raises():
    with pytest.raises(KeyError):
        add_earning({"d1": {"balance": 0, "total_rides": 0}}, "d1", 10)
