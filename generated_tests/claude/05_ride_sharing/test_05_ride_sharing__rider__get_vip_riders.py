import pytest
from rider import get_vip_riders


def make_riders():
    return {
        "u1": {"total_rides": 150, "active": True},
        "u2": {"total_rides": 149, "active": True},
        "u3": {"total_rides": 500, "active": False},
        "u4": {"total_rides": 1000, "active": True},
        "u5": {"total_rides": 0, "active": True},
    }


def test_returns_active_riders_with_150_plus():
    assert set(get_vip_riders(make_riders())) == {"u1", "u4"}


def test_boundary_150_included():
    assert "u1" in get_vip_riders(make_riders())


def test_boundary_149_excluded():
    assert "u2" not in get_vip_riders(make_riders())


def test_inactive_excluded():
    assert "u3" not in get_vip_riders(make_riders())


def test_empty_riders():
    assert get_vip_riders({}) == {}


def test_no_vips():
    riders = {"u1": {"total_rides": 10, "active": True}}
    assert get_vip_riders(riders) == {}


def test_values_are_same_objects():
    riders = make_riders()
    assert get_vip_riders(riders)["u4"] is riders["u4"]


def test_truthy_active_values():
    riders = {
        "a": {"total_rides": 200, "active": 1},
        "b": {"total_rides": 200, "active": 0},
        "c": {"total_rides": 200, "active": None},
    }
    assert set(get_vip_riders(riders)) == {"a"}


def test_input_not_modified():
    riders = make_riders()
    get_vip_riders(riders)
    assert len(riders) == 5


def test_missing_total_rides_raises():
    with pytest.raises(KeyError):
        get_vip_riders({"u1": {"active": True}})


def test_missing_active_raises():
    with pytest.raises(KeyError):
        get_vip_riders({"u1": {"total_rides": 200}})


def test_none_raises():
    with pytest.raises(AttributeError):
        get_vip_riders(None)
