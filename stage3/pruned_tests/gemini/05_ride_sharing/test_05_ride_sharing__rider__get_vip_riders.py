import pytest
from rider import get_vip_riders


def test_get_vip_riders_normal():
    riders = {
        "U1": {"total_rides": 150, "active": True},
        "U2": {"total_rides": 200, "active": False},
        "U3": {"total_rides": 149, "active": True},
        "U4": {"total_rides": 300, "active": True},
    }
    res = get_vip_riders(riders)
    assert set(res.keys()) == {"U1", "U4"}


def test_get_vip_riders_empty():
    assert get_vip_riders({}) == {}


def test_get_vip_riders_invalid_raises():
    with pytest.raises(AttributeError):
        get_vip_riders(None)
