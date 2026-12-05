import pytest
from driver import get_drivers_by_vehicle_type


def _drivers():
    return {
        "D1": {"vehicle_type": "sedan", "online": True},
        "D2": {"vehicle_type": "sedan", "online": False},
        "D3": {"vehicle_type": "suv", "online": True},
        "D4": {"vehicle_type": "sedan", "online": True},
    }


def test_filters_by_type_and_online():
    result = get_drivers_by_vehicle_type(_drivers(), "sedan")
    assert set(result) == {"D1", "D4"}


def test_other_type():
    assert set(get_drivers_by_vehicle_type(_drivers(), "suv")) == {"D3"}


def test_no_matching_type():
    assert get_drivers_by_vehicle_type(_drivers(), "bike") == {}


def test_offline_excluded():
    drivers = {"D1": {"vehicle_type": "suv", "online": False}}
    assert get_drivers_by_vehicle_type(drivers, "suv") == {}


def test_empty_drivers():
    assert get_drivers_by_vehicle_type({}, "sedan") == {}


def test_case_sensitive_type():
    assert get_drivers_by_vehicle_type(_drivers(), "SEDAN") == {}


def test_values_are_original_records():
    drivers = _drivers()
    result = get_drivers_by_vehicle_type(drivers, "suv")
    assert result["D3"] is drivers["D3"]


def test_truthy_online_value():
    drivers = {"D1": {"vehicle_type": "suv", "online": 1}}
    assert "D1" in get_drivers_by_vehicle_type(drivers, "suv")


def test_missing_vehicle_type_raises():
    with pytest.raises(KeyError):
        get_drivers_by_vehicle_type({"D1": {"online": True}}, "suv")


def test_missing_online_key_raises_for_matching_type():
    with pytest.raises(KeyError):
        get_drivers_by_vehicle_type({"D1": {"vehicle_type": "suv"}}, "suv")


def test_none_drivers_raises():
    with pytest.raises(AttributeError):
        get_drivers_by_vehicle_type(None, "suv")
