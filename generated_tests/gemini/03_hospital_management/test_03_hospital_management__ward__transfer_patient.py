import pytest
from ward import transfer_patient


def test_transfer_patient_success():
    wards = {
        "W1": {"total_beds": 5, "occupied_beds": 2, "patients": ["P1", "P2"], "active": True},
        "W2": {"total_beds": 3, "occupied_beds": 1, "patients": ["P3"], "active": True},
    }
    ok, msg = transfer_patient(wards, "W1", "W2", "P1")
    assert ok is True
    assert msg == "Patient transferred to W2"
    assert wards["W1"]["patients"] == ["P2"]
    assert wards["W1"]["occupied_beds"] == 1
    assert wards["W2"]["patients"] == ["P3", "P1"]
    assert wards["W2"]["occupied_beds"] == 2


def test_transfer_patient_target_last_bed():
    wards = {
        "W1": {"total_beds": 2, "occupied_beds": 1, "patients": ["P1"], "active": True},
        "W2": {"total_beds": 2, "occupied_beds": 1, "patients": ["P2"], "active": True},
    }
    ok, msg = transfer_patient(wards, "W1", "W2", "P1")
    assert ok is True
    assert msg == "Patient transferred to W2"
    assert wards["W1"]["occupied_beds"] == 0
    assert wards["W2"]["occupied_beds"] == 2
    assert "P1" in wards["W2"]["patients"]


def test_transfer_patient_source_ward_not_found():
    wards = {"W2": {"total_beds": 2, "occupied_beds": 0, "patients": [], "active": True}}
    ok, msg = transfer_patient(wards, "W1", "W2", "P1")
    assert ok is False
    assert msg == "Ward not found"


def test_transfer_patient_target_ward_not_found():
    wards = {"W1": {"total_beds": 2, "occupied_beds": 1, "patients": ["P1"], "active": True}}
    ok, msg = transfer_patient(wards, "W1", "W2", "P1")
    assert ok is False
    assert msg == "Ward not found"
    assert wards["W1"]["occupied_beds"] == 1


def test_transfer_patient_not_in_source_ward():
    wards = {
        "W1": {"total_beds": 2, "occupied_beds": 1, "patients": ["P2"], "active": True},
        "W2": {"total_beds": 2, "occupied_beds": 0, "patients": [], "active": True},
    }
    ok, msg = transfer_patient(wards, "W1", "W2", "P1")
    assert ok is False
    assert msg == "Patient not in source ward"
    assert wards["W1"]["occupied_beds"] == 1
    assert wards["W2"]["occupied_beds"] == 0


def test_transfer_patient_target_ward_full():
    wards = {
        "W1": {"total_beds": 2, "occupied_beds": 1, "patients": ["P1"], "active": True},
        "W2": {"total_beds": 1, "occupied_beds": 1, "patients": ["P2"], "active": True},
    }
    ok, msg = transfer_patient(wards, "W1", "W2", "P1")
    assert ok is False
    assert msg == "No beds available in target ward"
    assert wards["W1"]["patients"] == ["P1"]
    assert wards["W1"]["occupied_beds"] == 1
    assert wards["W2"]["patients"] == ["P2"]


def test_transfer_patient_same_ward_with_space():
    wards = {
        "W1": {"total_beds": 2, "occupied_beds": 1, "patients": ["P1"], "active": True},
    }
    ok, msg = transfer_patient(wards, "W1", "W1", "P1")
    assert ok is True
    assert msg == "Patient transferred to W1"
    assert wards["W1"]["patients"] == ["P1"]
    assert wards["W1"]["occupied_beds"] == 1


def test_transfer_patient_invalid_inputs():
    with pytest.raises(TypeError):
        transfer_patient(None, "W1", "W2", "P1")

    wards = {
        "W1": {"total_beds": 2, "occupied_beds": 1, "patients": ["P1"], "active": True},
        "W2": {"total_beds": 2, "occupied_beds": 0, "patients": [], "active": True},
    }
    ok, msg = transfer_patient(wards, "W1", "W2", None)
    assert ok is False
    assert msg == "Patient not in source ward"

    with pytest.raises(KeyError):
        transfer_patient({"W1": {}, "W2": {}}, "W1", "W2", "P1")
