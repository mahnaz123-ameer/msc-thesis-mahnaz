import pytest
from ward import assign_bed


def _make_ward(total_beds=2, occupied_beds=0, patients=None, active=True):
    return {
        "name": "General",
        "type": "general",
        "total_beds": total_beds,
        "occupied_beds": occupied_beds,
        "patients": list(patients) if patients is not None else [],
        "active": active,
    }


def test_assign_bed_success():
    wards = {"W1": _make_ward(total_beds=2, occupied_beds=0)}
    ok, msg = assign_bed(wards, "W1", "P1")
    assert ok is True
    assert msg == "Bed assigned"
    assert wards["W1"]["occupied_beds"] == 1
    assert wards["W1"]["patients"] == ["P1"]


def test_assign_bed_last_available():
    wards = {"W1": _make_ward(total_beds=2, occupied_beds=1, patients=["P1"])}
    ok, msg = assign_bed(wards, "W1", "P2")
    assert ok is True
    assert msg == "Bed assigned"
    assert wards["W1"]["occupied_beds"] == 2
    assert wards["W1"]["patients"] == ["P1", "P2"]


def test_assign_bed_ward_not_found():
    ok, msg = assign_bed({}, "W99", "P1")
    assert ok is False
    assert msg == "Ward not found"


def test_assign_bed_inactive_ward():
    wards = {"W1": _make_ward(total_beds=2, occupied_beds=2, active=False)}
    ok, msg = assign_bed(wards, "W1", "P1")
    assert ok is False
    assert msg == "Ward is not active"


def test_assign_bed_no_beds_available():
    wards = {"W1": _make_ward(total_beds=1, occupied_beds=1, patients=["P1"])}
    ok, msg = assign_bed(wards, "W1", "P2")
    assert ok is False
    assert msg == "No beds available"


def test_assign_bed_patient_already_in_ward():
    wards = {"W1": _make_ward(total_beds=3, occupied_beds=1, patients=["P1"])}
    ok, msg = assign_bed(wards, "W1", "P1")
    assert ok is False
    assert msg == "Patient already in this ward"
    assert wards["W1"]["occupied_beds"] == 1


def test_assign_bed_invalid_inputs():
    with pytest.raises(TypeError):
        assign_bed(None, "W1", "P1")
    with pytest.raises(KeyError):
        assign_bed({"W1": {}}, "W1", "P1")
