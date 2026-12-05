import copy

import pytest

from appointment import add_appointment_notes


def test_add_notes_to_existing_appointment():
    appointments = {"A1": {"patient": "Alice", "doctor": "Dr. Smith"}}

    success, message = add_appointment_notes(
        appointments, "A1", "Patient is stable."
    )

    assert success is True
    assert message == "Notes added"
    assert appointments["A1"]["notes"] == "Patient is stable."


def test_add_notes_preserves_other_appointment_fields():
    appointments = {
        "A1": {
            "patient": "Alice",
            "doctor": "Dr. Smith",
            "time": "10:30",
        }
    }

    add_appointment_notes(appointments, "A1", "Follow up in two weeks.")

    assert appointments["A1"] == {
        "patient": "Alice",
        "doctor": "Dr. Smith",
        "time": "10:30",
        "notes": "Follow up in two weeks.",
    }


def test_add_notes_overwrites_existing_notes():
    appointments = {"A1": {"notes": "Old notes"}}

    success, message = add_appointment_notes(
        appointments, "A1", "Updated notes"
    )

    assert success is True
    assert message == "Notes added"
    assert appointments["A1"]["notes"] == "Updated notes"


def test_add_notes_replaces_none_notes():
    appointments = {"A1": {"notes": None}}

    success, message = add_appointment_notes(
        appointments, "A1", "New clinical note"
    )

    assert success is True
    assert message == "Notes added"
    assert appointments["A1"]["notes"] == "New clinical note"


def test_add_notes_to_appointment_with_empty_details():
    appointments = {"A1": {}}

    success, message = add_appointment_notes(
        appointments, "A1", "First note"
    )

    assert success is True
    assert message == "Notes added"
    assert appointments["A1"]["notes"] == "First note"


def test_add_notes_returns_two_element_tuple():
    appointments = {"A1": {}}

    result = add_appointment_notes(appointments, "A1", "Note")

    assert isinstance(result, tuple)
    assert len(result) == 2
    assert result == (True, "Notes added")


def test_missing_appointment_returns_failure():
    appointments = {"A1": {"patient": "Alice"}}

    result = add_appointment_notes(
        appointments, "A2", "This should not be saved"
    )

    assert result == (False, "Appointment not found")
    assert "A2" not in appointments


def test_missing_appointment_does_not_modify_existing_data():
    appointments = {
        "A1": {"notes": "Existing note"},
        "A2": {"patient": "Bob"},
    }
    original = copy.deepcopy(appointments)

    success, message = add_appointment_notes(
        appointments, "A3", "Unknown appointment"
    )

    assert success is False
    assert message == "Appointment not found"
    assert appointments == original


def test_missing_appointment_in_empty_mapping():
    appointments = {}

    result = add_appointment_notes(appointments, "A1", "Some notes")

    assert result == (False, "Appointment not found")
    assert appointments == {}


def test_missing_appointment_with_none_id():
    appointments = {"A1": {}}

    result = add_appointment_notes(appointments, None, "Some notes")

    assert result == (False, "Appointment not found")
    assert appointments == {"A1": {}}


def test_other_appointments_are_not_modified():
    appointments = {
        "A1": {"notes": "Note for A1"},
        "A2": {"notes": "Note for A2"},
        "A3": {"patient": "Charlie"},
    }

    add_appointment_notes(appointments, "A2", "Updated note for A2")

    assert appointments["A1"]["notes"] == "Note for A1"
    assert appointments["A2"]["notes"] == "Updated note for A2"
    assert appointments["A3"] == {"patient": "Charlie"}


def test_integer_and_string_appointment_ids_are_distinct():
    appointments = {1: {"notes": "Integer ID note"}}

    result = add_appointment_notes(
        appointments, "1", "String ID note"
    )

    assert result == (False, "Appointment not found")
    assert appointments == {1: {"notes": "Integer ID note"}}


def test_add_notes_with_integer_appointment_id():
    appointments = {42: {"patient": "Dana"}}

    success, message = add_appointment_notes(
        appointments, 42, "Integer key note"
    )

    assert success is True
    assert message == "Notes added"
    assert appointments[42]["notes"] == "Integer key note"


def test_add_empty_string_notes():
    appointments = {"A1": {"notes": "Old"}}

    success, message = add_appointment_notes(appointments, "A1", "")

    assert success is True
    assert message == "Notes added"
    assert appointments["A1"]["notes"] == ""


def test_add_whitespace_and_unicode_notes():
    notes = "  Patient reports feeling better.\n\nWarning: 注意してください。  "

    appointments = {"A1": {}}
    success, message = add_appointment_notes(appointments, "A1", notes)

    assert success is True
    assert message == "Notes added"
    assert appointments["A1"]["notes"] == notes


def test_add_long_notes():
    notes = "Clinical observation. " * 1000

    appointments = {"A1": {}}
    success, message = add_appointment_notes(appointments, "A1", notes)

    assert success is True
    assert message == "Notes added"
    assert appointments["A1"]["notes"] == notes


def test_add_none_notes_is_stored_as_none():
    appointments = {"A1": {}}

    success, message = add_appointment_notes(appointments, "A1", None)

    assert success is True
    assert message == "Notes added"
    assert "notes" in appointments["A1"]
    assert appointments["A1"]["notes"] is None


@pytest.mark.parametrize(
    "notes",
    [
        "",
        " ",
        "\n\t",
        "A single note",
        "Line one\nLine two",
        "Unicode note: café, 日本語",
    ],
)
def test_various_string_notes_are_stored_verbatim(notes):
    appointments = {"A1": {}}

    success, message = add_appointment_notes(appointments, "A1", notes)

    assert success is True
    assert message == "Notes added"
    assert appointments["A1"]["notes"] == notes


@pytest.mark.parametrize(
    "notes",
    [
        ["list", "of", "notes"],
        {"text": "structured note", "severity": "low"},
        0,
        False,
    ],
)
def test_non_string_notes_are_stored_verbatim(notes):
    appointments = {"A1": {}}

    success, message = add_appointment_notes(appointments, "A1", notes)

    assert success is True
    assert message == "Notes added"
    assert appointments["A1"]["notes"] == notes


def test_mutable_notes_object_is_stored_by_reference():
    payload = {"text": "Structured note", "tags": ["follow-up"]}
    appointments = {"A1": {}}

    add_appointment_notes(appointments, "A1", payload)

    assert appointments["A1"]["notes"] is payload


def test_unhashable_appointment_id_raises_type_error():
    appointments = {"A1": {}}

    with pytest.raises(TypeError):
        add_appointment_notes(appointments, ["A1"], "Some notes")


def test_missing_appointment_with_unhashable_id_does_not_modify_mapping():
    appointments = {"A1": {"notes": "Existing"}}

    with pytest.raises(TypeError):
        add_appointment_notes(appointments, {"id": "A2"}, "Some notes")

    assert appointments == {"A1": {"notes": "Existing"}}
