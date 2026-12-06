import pytest
from ward import assign_bed


def _wards():
    return {
        "W1": {"name": "A", "type": "ICU", "total_beds": 2, "occupied_beds": 0, "patients": [], "active": True},
        "W2": {"name": "B", "type": "General", "total_beds": 1, "occupied_beds": 1, "patients": ["P9"], "active": True},
        "W3": {"name": "C", "type": "General", "total_beds": 5, "occupied_beds": 0, "patients": [], "active": False},
    }


def test_assign_success():
    wards = _wards()
    assert assign_bed(wards, "W1", "P1") == (True, "Bed assigned")
    assert wards["W1"]["patients"] == ["P1"]
    assert wards["W1"]["occupied_beds"] == 1


def test_fill_to_capacity():
    wards = _wards()
    assert assign_bed(wards, "W1", "P1")[0] is True
    assert assign_bed(wards, "W1", "P2")[0] is True
    assert assign_bed(wards, "W1", "P3") == (False, "No beds available")
    assert wards["W1"]["occupied_beds"] == 2
    assert wards["W1"]["patients"] == ["P1", "P2"]


def test_ward_not_found():
    assert assign_bed(_wards(), "W99", "P1") == (False, "Ward not found")


def test_inactive_ward():
    wards = _wards()
    assert assign_bed(wards, "W3", "P1") == (False, "Ward is not active")
    assert wards["W3"]["occupied_beds"] == 0


def test_full_ward():
    wards = _wards()
    assert assign_bed(wards, "W2", "P1") == (False, "No beds available")
    assert wards["W2"]["patients"] == ["P9"]


def test_full_checked_before_duplicate():
    wards = _wards()
    assert assign_bed(wards, "W2", "P9") == (False, "No beds available")


def test_duplicate_patient():
    wards = _wards()
    assign_bed(wards, "W1", "P1")
    assert assign_bed(wards, "W1", "P1") == (False, "Patient already in this ward")
    assert wards["W1"]["occupied_beds"] == 1


def test_inactive_checked_before_capacity():
    wards = _wards()
    wards["W3"]["occupied_beds"] = 5
    assert assign_bed(wards, "W3", "P1") == (False, "Ward is not active")


def test_over_capacity_state():
    wards = _wards()
    wards["W1"]["occupied_beds"] = 3
    assert assign_bed(wards, "W1", "P1") == (False, "No beds available")


def test_empty_wards():
    assert assign_bed({}, "W1", "P1") == (False, "Ward not found")


def test_other_wards_unchanged():
    wards = _wards()
    assign_bed(wards, "W1", "P1")
    assert wards["W2"]["patients"] == ["P9"]
    assert wards["W3"]["patients"] == []


def test_missing_active_key_raises():
    with pytest.raises(KeyError):
        assign_bed({"W1": {"total_beds": 1, "occupied_beds": 0, "patients": []}}, "W1", "P1")


def test_none_wards_raises():
    with pytest.raises(TypeError):
        assign_bed(None, "W1", "P1")
