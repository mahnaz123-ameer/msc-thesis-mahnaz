import pytest
from driver import is_driver_eligible_for_ride


def test_is_driver_eligible_true():
    drivers = {"D1": {"verified": True, "active": True, "online": True}}
    assert is_driver_eligible_for_ride(drivers, "D1") is True


@pytest.mark.parametrize("flags", [
    {"verified": False, "active": True, "online": True},
    {"verified": True, "active": False, "online": True},
    {"verified": True, "active": True, "online": False},
    {"verified": False, "active": False, "online": False},
])
def test_is_driver_eligible_false_flags(flags):
    drivers = {"D1": flags}
    assert is_driver_eligible_for_ride(drivers, "D1") is False


def test_is_driver_eligible_missing_driver():
    assert is_driver_eligible_for_ride({}, "D1") is False
    assert is_driver_eligible_for_ride({"D1": {"verified": True, "active": True, "online": True}}, None) is False


def test_is_driver_eligible_missing_key_raises():
    with pytest.raises(KeyError):
        is_driver_eligible_for_ride({"D1": {"verified": True}}, "D1")
