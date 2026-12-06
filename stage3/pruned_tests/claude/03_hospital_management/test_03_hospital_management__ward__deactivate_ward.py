import pytest
from ward import deactivate_ward


def _wards():
    return {
        "W1": {"occupied_beds": 0, "active": True, "patients": []},
        "W2": {"occupied_beds": 2, "active": True, "patients": ["P1", "P2"]},
    }


def test_deactivate_success():
    wards = _wards()
    assert deactivate_ward(wards, "W1") == (True, "Ward deactivated")
    assert wards["W1"]["active"] is False


def test_ward_not_found():
    assert deactivate_ward(_wards(), "W99") == (False, "Ward not found")


def test_ward_with_patients():
    wards = _wards()
    assert deactivate_ward(wards, "W2") == (False, "Cannot deactivate ward with patients")
    assert wards["W2"]["active"] is True


def test_already_inactive_still_succeeds():
    wards = _wards()
    deactivate_ward(wards, "W1")
    assert deactivate_ward(wards, "W1") == (True, "Ward deactivated")
    assert wards["W1"]["active"] is False


def test_one_patient_blocks():
    wards = {"W1": {"occupied_beds": 1, "active": True}}
    assert deactivate_ward(wards, "W1")[0] is False


def test_negative_occupied_allows():
    wards = {"W1": {"occupied_beds": -1, "active": True}}
    assert deactivate_ward(wards, "W1")[0] is True


def test_empty_wards():
    assert deactivate_ward({}, "W1") == (False, "Ward not found")


def test_other_wards_unaffected():
    wards = _wards()
    deactivate_ward(wards, "W1")
    assert wards["W2"]["active"] is True


def test_missing_occupied_key_raises():
    with pytest.raises(KeyError):
        deactivate_ward({"W1": {"active": True}}, "W1")


def test_none_wards_raises():
    with pytest.raises(TypeError):
        deactivate_ward(None, "W1")
