import pytest
from ward import transfer_patient


def _wards():
    return {
        "W1": {"name": "A", "type": "General", "total_beds": 3, "occupied_beds": 1, "patients": ["P1"], "active": True},
        "W2": {"name": "B", "type": "ICU", "total_beds": 2, "occupied_beds": 0, "patients": [], "active": True},
        "W3": {"name": "C", "type": "ICU", "total_beds": 1, "occupied_beds": 1, "patients": ["P5"], "active": True},
    }


def test_transfer_success():
    wards = _wards()
    assert transfer_patient(wards, "W1", "W2", "P1") == (True, "Patient transferred to W2")
    assert wards["W1"]["patients"] == []
    assert wards["W1"]["occupied_beds"] == 0
    assert wards["W2"]["patients"] == ["P1"]
    assert wards["W2"]["occupied_beds"] == 1


def test_source_ward_not_found():
    assert transfer_patient(_wards(), "W9", "W2", "P1") == (False, "Ward not found")


def test_target_ward_not_found():
    wards = _wards()
    assert transfer_patient(wards, "W1", "W9", "P1") == (False, "Ward not found")
    assert wards["W1"]["patients"] == ["P1"]


def test_patient_not_in_source():
    wards = _wards()
    assert transfer_patient(wards, "W1", "W2", "P9") == (False, "Patient not in source ward")


def test_target_full():
    wards = _wards()
    assert transfer_patient(wards, "W1", "W3", "P1") == (False, "No beds available in target ward")
    assert wards["W1"]["patients"] == ["P1"]
    assert wards["W3"]["patients"] == ["P5"]


def test_patient_check_before_capacity():
    assert transfer_patient(_wards(), "W1", "W3", "P9") == (False, "Patient not in source ward")


def test_transfer_back_and_forth():
    wards = _wards()
    transfer_patient(wards, "W1", "W2", "P1")
    assert transfer_patient(wards, "W2", "W1", "P1") == (True, "Patient transferred to W1")
    assert wards["W1"]["patients"] == ["P1"]
    assert wards["W2"]["patients"] == []


def test_same_ward_transfer():
    wards = _wards()
    ok, msg = transfer_patient(wards, "W1", "W1", "P1")
    assert ok is True
    assert msg == "Patient transferred to W1"
    assert wards["W1"]["patients"] == ["P1"]
    assert wards["W1"]["occupied_beds"] == 1


def test_inactive_target_still_reports_success_but_patient_released():
    wards = _wards()
    wards["W2"]["active"] = False
    ok, _ = transfer_patient(wards, "W1", "W2", "P1")
    assert ok is True
    assert wards["W1"]["patients"] == []
    assert wards["W2"]["patients"] == []


def test_empty_wards():
    assert transfer_patient({}, "W1", "W2", "P1") == (False, "Ward not found")


def test_none_wards_raises():
    with pytest.raises(TypeError):
        transfer_patient(None, "W1", "W2", "P1")
