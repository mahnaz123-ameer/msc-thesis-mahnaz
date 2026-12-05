import pytest
from driver import go_online


def _d(verified=True, active=True, online=False):
    return {"verified": verified, "active": active, "online": online}


def test_go_online_success():
    drivers = {"D1": _d()}
    assert go_online(drivers, "D1") == (True, "Driver is now online")
    assert drivers["D1"]["online"] is True


def test_already_online_still_success():
    drivers = {"D1": _d(online=True)}
    assert go_online(drivers, "D1") == (True, "Driver is now online")
    assert drivers["D1"]["online"] is True


def test_driver_not_found():
    assert go_online({}, "D1") == (False, "Driver not found")


def test_not_verified():
    drivers = {"D1": _d(verified=False)}
    assert go_online(drivers, "D1") == (False, "Driver not verified")
    assert drivers["D1"]["online"] is False


def test_inactive():
    drivers = {"D1": _d(active=False)}
    assert go_online(drivers, "D1") == (False, "Driver account is inactive")
    assert drivers["D1"]["online"] is False


def test_verification_checked_before_active():
    drivers = {"D1": _d(verified=False, active=False)}
    assert go_online(drivers, "D1") == (False, "Driver not verified")


def test_other_drivers_unaffected():
    drivers = {"D1": _d(), "D2": _d()}
    go_online(drivers, "D1")
    assert drivers["D2"]["online"] is False


def test_missing_verified_key_raises():
    with pytest.raises(KeyError):
        go_online({"D1": {"active": True}}, "D1")


def test_none_drivers_raises():
    with pytest.raises(TypeError):
        go_online(None, "D1")
