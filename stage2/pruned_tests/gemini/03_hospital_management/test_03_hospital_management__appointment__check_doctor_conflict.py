import pytest

from appointment import check_doctor_conflict


def test_no_conflict_when_appointments_empty():
    assert check_doctor_conflict({}, "D1", "2026-12-10", "10:00") is False


def test_conflict_detected_for_matching_doctor_date_and_slot():
    appointments = {
        "A1": {
            "doctor_id": "D1",
            "date": "2026-12-10",
            "time_slot": "10:00",
            "status": "scheduled",
        }
    }

    assert check_doctor_conflict(appointments, "D1", "2026-12-10", "10:00") is True


def test_no_conflict_when_other_fields_differ():
    appointments = {
        "A1": {
            "doctor_id": "D1",
            "date": "2026-12-10",
            "time_slot": "10:00",
            "status": "scheduled",
        }
    }

    assert check_doctor_conflict(appointments, "D2", "2026-12-10", "10:00") is False
    assert check_doctor_conflict(appointments, "D1", "2026-12-11", "10:00") is False
    assert check_doctor_conflict(appointments, "D1", "2026-12-10", "11:00") is False


def test_cancelled_appointment_does_not_cause_conflict():
    appointments = {
        "A1": {
            "doctor_id": "D1",
            "date": "2026-12-10",
            "time_slot": "10:00",
            "status": "cancelled",
        }
    }

    assert check_doctor_conflict(appointments, "D1", "2026-12-10", "10:00") is False


def test_non_cancelled_statuses_still_cause_conflict():
    appointments = {
        "A1": {
            "doctor_id": "D1",
            "date": "2026-12-10",
            "time_slot": "10:00",
            "status": "completed",
        },
        "A2": {
            "doctor_id": "D2",
            "date": "2026-12-10",
            "time_slot": "10:00",
            "status": "confirmed",
        },
    }

    assert check_doctor_conflict(appointments, "D1", "2026-12-10", "10:00") is True
    assert check_doctor_conflict(appointments, "D2", "2026-12-10", "10:00") is True


def test_exclude_id_skips_matching_appointment():
    appointments = {
        "A1": {
            "doctor_id": "D1",
            "date": "2026-12-10",
            "time_slot": "10:00",
            "status": "scheduled",
        }
    }

    assert check_doctor_conflict(appointments, "D1", "2026-12-10", "10:00", exclude_id="A1") is False
    assert check_doctor_conflict(appointments, "D1", "2026-12-10", "10:00", exclude_id="A2") is True


def test_multiple_appointments_one_conflicting():
    appointments = {
        "A1": {
            "doctor_id": "D1",
            "date": "2026-12-10",
            "time_slot": "09:00",
            "status": "scheduled",
        },
        "A2": {
            "doctor_id": "D1",
            "date": "2026-12-10",
            "time_slot": "10:00",
            "status": "cancelled",
        },
        "A3": {
            "doctor_id": "D1",
            "date": "2026-12-10",
            "time_slot": "10:00",
            "status": "scheduled",
        },
    }

    assert check_doctor_conflict(appointments, "D1", "2026-12-10", "10:00") is True
    assert check_doctor_conflict(appointments, "D1", "2026-12-10", "10:00", exclude_id="A3") is False


def test_invalid_inputs_raise_expected_exceptions():
    with pytest.raises(AttributeError):
        check_doctor_conflict(None, "D1", "2026-12-10", "10:00")  # type: ignore[arg-type]

    malformed = {"A1": {"doctor_id": "D1", "date": "2026-12-10"}}
    with pytest.raises(KeyError):
        check_doctor_conflict(malformed, "D1", "2026-12-10", "10:00")
