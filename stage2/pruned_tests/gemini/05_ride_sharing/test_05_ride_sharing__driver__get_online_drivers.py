import pytest
from driver import get_online_drivers


def test_get_online_drivers_normal():
    drivers = {
        "D1": {"name": "A", "online": True},
        "D2": {"name": "B", "online": False},
        "D3": {"name": "C", "online": True},
    }
    res = get_online_drivers(drivers)
    assert set(res.keys()) == {"D1", "D3"}


def test_get_online_drivers_empty_and_all_offline():
    assert get_online_drivers({}) == {}
    assert get_online_drivers({"D1": {"online": False}}) == {}


def test_get_online_drivers_invalid_raises():
    with pytest.raises(AttributeError):
        get_online_drivers(None)
    with pytest.raises(KeyError):
        get_online_drivers({"D1": {}})
