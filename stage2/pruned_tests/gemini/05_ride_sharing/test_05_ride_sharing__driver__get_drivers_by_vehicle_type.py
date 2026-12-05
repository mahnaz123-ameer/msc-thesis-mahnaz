import pytest
from driver import get_drivers_by_vehicle_type


def test_get_drivers_by_vehicle_type_normal():
    drivers = {
        "D1": {"vehicle_type": "bike", "online": True},
        "D2": {"vehicle_type": "bike", "online": False},
        "D3": {"vehicle_type": "car", "online": True},
        "D4": {"vehicle_type": "bike", "online": True},
    }
    res = get_drivers_by_vehicle_type(drivers, "bike")
    assert set(res.keys()) == {"D1", "D4"}


def test_get_drivers_by_vehicle_type_empty_and_no_match():
    assert get_drivers_by_vehicle_type({}, "car") == {}
    drivers = {"D1": {"vehicle_type": "car", "online": False}}
    assert get_drivers_by_vehicle_type(drivers, "car") == {}
    assert get_drivers_by_vehicle_type(drivers, "cng") == {}


def test_get_drivers_by_vehicle_type_none_type():
    drivers = {"D1": {"vehicle_type": "car", "online": True}}
    assert get_drivers_by_vehicle_type(drivers, None) == {}


def test_get_drivers_by_vehicle_type_missing_key_raises():
    with pytest.raises(KeyError):
        get_drivers_by_vehicle_type({"D1": {"online": True}}, "car")
