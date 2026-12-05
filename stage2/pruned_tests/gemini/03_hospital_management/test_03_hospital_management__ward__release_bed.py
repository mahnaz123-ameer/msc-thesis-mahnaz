import pytest
from ward import release_bed


def test_release_bed_success():
    wards = {
        "W1": {"total_beds": 5, "occupied_beds": 2, "patients": ["P1", "P2"]}
    }
    ok, msg = release_bed(wards, "W1", "P1")
    assert ok is True
    assert msg == "Bed released"
    assert wards["W1"]["patients"] == ["P2"]
    assert wards["W1"]["occupied_beds"] == 1


def test_release_bed_last_patient():
    wards = {
        "W1": {"total_beds": 5, "occupied_beds": 1, "patients": ["P1"]}
    }
    ok, msg = release_bed(wards, "W1", "P1")
    assert ok is True
    assert msg == "Bed released"
    assert wards["W1"]["patients"] == []
    assert wards["W1"]["occupied_beds"] == 0


def test_release_bed_ward_not_found():
    wards = {"W1": {"total_beds": 5, "occupied_beds": 1, "patients": ["P1"]}}
    ok, msg = release_bed(wards, "W99", "P1")
    assert ok is False
    assert msg == "Ward not found"
    assert wards["W1"]["occupied_beds"] == 1


def test_release_bed_empty_wards():
    ok, msg = release_bed({}, "W1", "P1")
    assert ok is False
    assert msg == "Ward not found"


def test_release_bed_patient_not_in_ward():
    wards = {"W1": {"total_beds": 5, "occupied_beds": 1, "patients": ["P1"]}}
    ok, msg = release_bed(wards, "W1", "P2")
    assert ok is False
    assert msg == "Patient not in this ward"
    assert wards["W1"]["patients"] == ["P1"]
    assert wards["W1"]["occupied_beds"] == 1


def test_release_bed_twice_fails_second_time():
    wards = {"W1": {"total_beds": 5, "occupied_beds": 1, "patients": ["P1"]}}
    ok1, _ = release_bed(wards, "W1", "P1")
    ok2, msg2 = release_bed(wards, "W1", "P1")
    assert ok1 is True
    assert ok2 is False
    assert msg2 == "Patient not in this ward"
    assert wards["W1"]["occupied_beds"] == 0


def test_release_bed_invalid_inputs():
    with pytest.raises(TypeError):
        release_bed(None, "W1", "P1")

    wards = {"W1": {"total_beds": 5, "occupied_beds": 1, "patients": ["P1"]}}
    ok, msg = release_bed(wards, "W1", None)
    assert ok is False
    assert msg == "Patient not in this ward"

    with pytest.raises(KeyError):
        release_bed({"W1": {}}, "W1", "P1")
