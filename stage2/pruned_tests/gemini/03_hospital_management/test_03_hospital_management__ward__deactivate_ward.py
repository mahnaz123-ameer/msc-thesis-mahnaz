import pytest
from ward import deactivate_ward


def test_deactivate_ward_success():
    wards = {"W1": {"occupied_beds": 0, "active": True}}
    ok, msg = deactivate_ward(wards, "W1")
    assert ok is True
    assert msg == "Ward deactivated"
    assert wards["W1"]["active"] is False


def test_deactivate_already_inactive_empty_ward():
    wards = {"W1": {"occupied_beds": 0, "active": False}}
    ok, msg = deactivate_ward(wards, "W1")
    assert ok is True
    assert msg == "Ward deactivated"
    assert wards["W1"]["active"] is False


def test_deactivate_ward_not_found():
    ok, msg = deactivate_ward({}, "W99")
    assert ok is False
    assert msg == "Ward not found"


def test_deactivate_ward_with_patients():
    wards = {"W1": {"occupied_beds": 1, "active": True}}
    ok, msg = deactivate_ward(wards, "W1")
    assert ok is False
    assert msg == "Cannot deactivate ward with patients"
    assert wards["W1"]["active"] is True


def test_deactivate_ward_invalid_inputs():
    with pytest.raises(TypeError):
        deactivate_ward(None, "W1")
    with pytest.raises(KeyError):
        deactivate_ward({"W1": {"active": True}}, "W1")
