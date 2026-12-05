import pytest
from driver import is_driver_eligible_for_ride


def _d(verified=True, active=True, online=True):
    return {"verified": verified, "active": active, "online": online}


def test_eligible():
    assert is_driver_eligible_for_ride({"D1": _d()}, "D1") is True


@pytest.mark.parametrize("kwargs", [
    {"verified": False}, {"active": False}, {"online": False},
    {"verified": False, "active": False, "online": False},
])
def test_not_eligible(kwargs):
    assert not is_driver_eligible_for_ride({"D1": _d(**kwargs)}, "D1")


def test_unknown_driver():
    assert is_driver_eligible_for_ride({"D1": _d()}, "D2") is False


def test_empty_drivers():
    assert is_driver_eligible_for_ride({}, "D1") is False


def test_does_not_mutate():
    drivers = {"D1": _d(online=False)}
    is_driver_eligible_for_ride(drivers, "D1")
    assert drivers["D1"] == _d(online=False)


def test_missing_key_raises():
    with pytest.raises(KeyError):
        is_driver_eligible_for_ride({"D1": {"verified": True, "active": True}}, "D1")


def test_none_drivers_raises():
    with pytest.raises(TypeError):
        is_driver_eligible_for_ride(None, "D1")
