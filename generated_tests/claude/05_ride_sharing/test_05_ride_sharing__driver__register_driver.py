import pytest
from driver import register_driver


def _register(drivers, driver_id="D1"):
    return register_driver(
        drivers, driver_id, "Alice", "01700000000", "car", "DHA-1234", "LIC-001"
    )


def test_register_new_driver_returns_success():
    drivers = {}
    assert _register(drivers) == (True, "Driver registered")


def test_register_driver_adds_entry():
    drivers = {}
    _register(drivers)
    assert "D1" in drivers


def test_register_driver_stores_given_fields():
    drivers = {}
    _register(drivers)
    d = drivers["D1"]
    assert d["name"] == "Alice"
    assert d["phone"] == "01700000000"
    assert d["vehicle_type"] == "car"
    assert d["vehicle_number"] == "DHA-1234"
    assert d["license_number"] == "LIC-001"


def test_register_driver_default_flags():
    drivers = {}
    _register(drivers)
    d = drivers["D1"]
    assert d["verified"] is False
    assert d["active"] is False
    assert d["online"] is False


def test_register_driver_default_counters():
    drivers = {}
    _register(drivers)
    d = drivers["D1"]
    assert d["total_earnings"] == 0
    assert d["total_rides"] == 0
    assert d["rating"] == []
    assert d["balance"] == 0


def test_register_driver_has_exact_keys():
    drivers = {}
    _register(drivers)
    assert set(drivers["D1"].keys()) == {
        "name", "phone", "vehicle_type", "vehicle_number", "license_number",
        "verified", "active", "online", "total_earnings", "total_rides",
        "rating", "balance",
    }


def test_register_multiple_drivers():
    drivers = {}
    assert _register(drivers, "D1")[0] is True
    assert _register(drivers, "D2")[0] is True
    assert len(drivers) == 2


def test_register_drivers_have_independent_rating_lists():
    drivers = {}
    _register(drivers, "D1")
    _register(drivers, "D2")
    drivers["D1"]["rating"].append(5)
    assert drivers["D2"]["rating"] == []


def test_register_duplicate_driver_returns_failure():
    drivers = {}
    _register(drivers)
    assert _register(drivers) == (False, "Driver ID already exists")


def test_register_duplicate_does_not_overwrite_existing():
    drivers = {"D1": {"name": "Original"}}
    result = register_driver(drivers, "D1", "New", "1", "bike", "X", "Y")
    assert result == (False, "Driver ID already exists")
    assert drivers["D1"] == {"name": "Original"}


def test_register_driver_with_empty_strings():
    drivers = {}
    result = register_driver(drivers, "D1", "", "", "", "", "")
    assert result == (True, "Driver registered")
    assert drivers["D1"]["name"] == ""


def test_register_driver_with_integer_id():
    drivers = {}
    result = register_driver(drivers, 42, "Bob", "1", "bike", "V", "L")
    assert result == (True, "Driver registered")
    assert 42 in drivers


def test_register_driver_with_none_id_is_allowed():
    drivers = {}
    result = register_driver(drivers, None, "Bob", "1", "bike", "V", "L")
    assert result[0] is True
    assert None in drivers


def test_register_driver_none_drivers_raises_type_error():
    with pytest.raises(TypeError):
        register_driver(None, "D1", "A", "1", "car", "V", "L")


def test_register_driver_unhashable_id_raises_type_error():
    with pytest.raises(TypeError):
        register_driver({}, ["D1"], "A", "1", "car", "V", "L")


def test_register_driver_missing_arguments_raises_type_error():
    with pytest.raises(TypeError):
        register_driver({}, "D1", "A")
