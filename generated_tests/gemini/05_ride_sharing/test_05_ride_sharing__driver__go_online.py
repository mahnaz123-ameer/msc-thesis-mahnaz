import pytest
from driver import go_online


def test_go_online_normal():
    drivers = {"D1": {"verified": True, "active": True, "online": False}}
    ok, msg = go_online(drivers, "D1")
    assert ok is True
    assert msg == "Driver is now online"
    assert drivers["D1"]["online"] is True


def test_go_online_already_online():
    drivers = {"D1": {"verified": True, "active": True, "online": True}}
    ok, msg = go_online(drivers, "D1")
    assert ok is True
    assert msg == "Driver is now online"


def test_go_online_not_found():
    ok, msg = go_online({}, "D1")
    assert ok is False
    assert msg == "Driver not found"


def test_go_online_not_verified():
    drivers = {"D1": {"verified": False, "active": True, "online": False}}
    ok, msg = go_online(drivers, "D1")
    assert ok is False
    assert msg == "Driver not verified"
    assert drivers["D1"]["online"] is False


def test_go_online_inactive():
    drivers = {"D1": {"verified": True, "active": False, "online": False}}
    ok, msg = go_online(drivers, "D1")
    assert ok is False
    assert msg == "Driver account is inactive"
    assert drivers["D1"]["online"] is False
