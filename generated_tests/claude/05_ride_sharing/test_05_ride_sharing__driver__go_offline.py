import pytest
from driver import go_offline


@pytest.fixture
def drivers():
    return {
        "D1": {"name": "Alice", "online": True, "active": True},
        "D2": {"name": "Bob", "online": False, "active": True},
    }


def test_go_offline_online_driver_returns_success(drivers):
    result = go_offline(drivers, "D1")
    assert result == (True, "Driver is now offline")


def test_go_offline_sets_online_flag_false(drivers):
    go_offline(drivers, "D1")
    assert drivers["D1"]["online"] is False


def test_go_offline_already_offline_driver_still_succeeds(drivers):
    result = go_offline(drivers, "D2")
    assert result == (True, "Driver is now offline")
    assert drivers["D2"]["online"] is False


def test_go_offline_does_not_affect_other_drivers(drivers):
    go_offline(drivers, "D1")
    assert drivers["D2"]["online"] is False
    assert drivers["D1"]["active"] is True
    assert drivers["D1"]["name"] == "Alice"


def test_go_offline_called_twice_is_idempotent(drivers):
    go_offline(drivers, "D1")
    result = go_offline(drivers, "D1")
    assert result == (True, "Driver is now offline")
    assert drivers["D1"]["online"] is False


def test_go_offline_driver_without_online_key_adds_it():
    drivers = {"D1": {"name": "Alice"}}
    result = go_offline(drivers, "D1")
    assert result[0] is True
    assert drivers["D1"]["online"] is False


def test_go_offline_unknown_driver_returns_failure(drivers):
    result = go_offline(drivers, "UNKNOWN")
    assert result == (False, "Driver not found")


def test_go_offline_unknown_driver_does_not_modify_dict(drivers):
    snapshot = {k: dict(v) for k, v in drivers.items()}
    go_offline(drivers, "UNKNOWN")
    assert drivers == snapshot


def test_go_offline_empty_drivers_dict():
    drivers = {}
    assert go_offline(drivers, "D1") == (False, "Driver not found")
    assert drivers == {}


def test_go_offline_none_driver_id(drivers):
    assert go_offline(drivers, None) == (False, "Driver not found")


def test_go_offline_driver_id_type_mismatch(drivers):
    assert go_offline({1: {"online": True}}, "1") == (False, "Driver not found")


def test_go_offline_none_drivers_raises_type_error():
    with pytest.raises(TypeError):
        go_offline(None, "D1")


def test_go_offline_unhashable_driver_id_raises_type_error(drivers):
    with pytest.raises(TypeError):
        go_offline(drivers, ["D1"])
