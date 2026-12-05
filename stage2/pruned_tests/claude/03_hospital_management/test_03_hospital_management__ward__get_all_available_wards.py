import pytest
from ward import get_all_available_wards


def _wards():
    return {
        "W1": {"total_beds": 5, "occupied_beds": 2, "active": True},
        "W2": {"total_beds": 3, "occupied_beds": 3, "active": True},
        "W3": {"total_beds": 5, "occupied_beds": 0, "active": False},
        "W4": {"total_beds": 1, "occupied_beds": 0, "active": True},
    }


def test_returns_available_wards():
    assert set(get_all_available_wards(_wards())) == {"W1", "W4"}


def test_full_ward_excluded():
    assert "W2" not in get_all_available_wards(_wards())


def test_inactive_excluded():
    assert "W3" not in get_all_available_wards(_wards())


def test_empty_wards():
    assert get_all_available_wards({}) == {}


def test_none_available():
    wards = {"W1": {"total_beds": 1, "occupied_beds": 1, "active": True}}
    assert get_all_available_wards(wards) == {}


def test_over_capacity_excluded():
    wards = {"W1": {"total_beds": 1, "occupied_beds": 2, "active": True}}
    assert get_all_available_wards(wards) == {}


def test_zero_bed_ward_excluded():
    wards = {"W1": {"total_beds": 0, "occupied_beds": 0, "active": True}}
    assert get_all_available_wards(wards) == {}


def test_returns_same_objects():
    wards = _wards()
    assert get_all_available_wards(wards)["W1"] is wards["W1"]


def test_does_not_mutate():
    wards = _wards()
    before = {k: dict(v) for k, v in wards.items()}
    get_all_available_wards(wards)
    assert wards == before


def test_missing_key_raises():
    with pytest.raises(KeyError):
        get_all_available_wards({"W1": {"active": True, "total_beds": 2}})


def test_inactive_short_circuits_missing_keys():
    assert get_all_available_wards({"W1": {"active": False}}) == {}


def test_none_input_raises():
    with pytest.raises(AttributeError):
        get_all_available_wards(None)
