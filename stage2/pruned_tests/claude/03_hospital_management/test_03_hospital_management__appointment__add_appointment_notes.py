import pytest
from appointment import add_appointment_notes


@pytest.fixture
def appointments():
    return {
        "AP1": {"patient_id": "P1", "doctor_id": "D1", "status": "scheduled"},
        "AP2": {"patient_id": "P2", "doctor_id": "D2", "status": "completed", "notes": "old"},
    }


def test_add_notes_success(appointments):
    assert add_appointment_notes(appointments, "AP1", "Patient stable") == (True, "Notes added")
    assert appointments["AP1"]["notes"] == "Patient stable"


def test_overwrites_existing_notes(appointments):
    ok, msg = add_appointment_notes(appointments, "AP2", "new notes")
    assert ok is True
    assert appointments["AP2"]["notes"] == "new notes"


def test_missing_appointment(appointments):
    assert add_appointment_notes(appointments, "AP99", "x") == (False, "Appointment not found")


def test_missing_appointment_does_not_change_dict(appointments):
    before = {k: dict(v) for k, v in appointments.items()}
    add_appointment_notes(appointments, "AP99", "x")
    assert appointments == before


def test_empty_appointments():
    assert add_appointment_notes({}, "AP1", "x") == (False, "Appointment not found")


def test_other_fields_untouched(appointments):
    add_appointment_notes(appointments, "AP1", "n")
    assert appointments["AP1"]["status"] == "scheduled"
    assert appointments["AP1"]["patient_id"] == "P1"


def test_other_appointments_untouched(appointments):
    add_appointment_notes(appointments, "AP1", "n")
    assert appointments["AP2"]["notes"] == "old"


def test_empty_string_notes(appointments):
    assert add_appointment_notes(appointments, "AP1", "") == (True, "Notes added")
    assert appointments["AP1"]["notes"] == ""


def test_none_notes_stored(appointments):
    ok, _ = add_appointment_notes(appointments, "AP1", None)
    assert ok is True
    assert appointments["AP1"]["notes"] is None


def test_long_unicode_notes(appointments):
    text = "Blutdruck ↑ — 患者 " * 500
    add_appointment_notes(appointments, "AP1", text)
    assert appointments["AP1"]["notes"] == text


def test_non_string_notes_stored_as_is(appointments):
    notes = {"bp": "120/80"}
    add_appointment_notes(appointments, "AP1", notes)
    assert appointments["AP1"]["notes"] is notes


def test_called_twice_keeps_last(appointments):
    add_appointment_notes(appointments, "AP1", "first")
    add_appointment_notes(appointments, "AP1", "second")
    assert appointments["AP1"]["notes"] == "second"


def test_id_is_case_sensitive(appointments):
    assert add_appointment_notes(appointments, "ap1", "x")[0] is False


def test_returns_tuple(appointments):
    result = add_appointment_notes(appointments, "AP1", "x")
    assert isinstance(result, tuple) and len(result) == 2


def test_none_appointments_raises():
    with pytest.raises(TypeError):
        add_appointment_notes(None, "AP1", "x")


def test_unhashable_id_raises(appointments):
    with pytest.raises(TypeError):
        add_appointment_notes(appointments, ["AP1"], "x")
