import pytest
from ward import release_bed


def _wards():
    return {
        "W1": {"total_beds": 5, "occupied_beds": 2, "patients": ["P1", "P2"], "active": True},
        "W2": {"total_beds": 5, "occupied_beds": 0, "patients": [], "active": True},
    }


def test_release_success():
    wards = _wards()
    assert release_bed(wards, "W1", "P1") == (True, "Bed released")
    assert wards["W1"]["patients"] == ["P2"]
    assert wards["W1"]["occupied_beds"] == 1


def test_release_all():
    wards = _wards()
    release_bed(wards, "W1", "P1")
    release_bed(wards, "W1", "P2")
    assert wards["W1"]["patients"] == []
    assert wards["W1"]["occupied_beds"] == 0


def test_ward_not_found():
    assert release_bed(_wards(), "W9", "P1") == (False, "Ward not found")


def test_patient_not_in_ward():
    wards = _wards()
    assert release_bed(wards, "W1", "P9") == (False, "Patient not in this ward")
    assert wards["W1"]["occupied_beds"] == 2


def test_empty_ward():
    assert release_bed(_wards(), "W2", "P1") == (False, "Patient not in this ward")


def test_double_release():
    wards = _wards()
    release_bed(wards, "W1", "P1")
    assert release_bed(wards, "W1", "P1") == (False, "Patient not in this ward")
    assert wards["W1"]["occupied_beds"] == 1


def test_patient_in_other_ward():
    wards = _wards()
    assert release_bed(wards, "W2", "P1")[0] is False
    assert wards["W1"]["patients"] == ["P1", "P2"]


def test_duplicate_entry_removes_one():
    wards = {"W1": {"occupied_beds": 2, "patients": ["P1", "P1"]}}
    release_bed(wards, "W1", "P1")
    assert wards["W1"]["patients"] == ["P1"]
    assert wards["W1"]["occupied_beds"] == 1


def test_empty_wards():
    assert release_bed({}, "W1", "P1") == (False, "Ward not found")


def test_missing_patients_key_raises():
    with pytest.raises(KeyError):
        release_bed({"W1": {"occupied_beds": 1}}, "W1", "P1")


def test_none_wards_raises():
    with pytest.raises(TypeError):
        release_bed(None, "W1", "P1")
