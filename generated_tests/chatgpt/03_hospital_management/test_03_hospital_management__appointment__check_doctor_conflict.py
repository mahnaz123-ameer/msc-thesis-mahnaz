import pytest

from appointment import check_doctor_conflict


def create_appointments():
    return {
        1: {
            "doctor_id": 101,
            "date": "2026-12-05",
            "time_slot": "10:00 AM",
            "status": "scheduled",
        },
        2: {
            "doctor_id": 102,
            "date": "2026-12-05",
            "time_slot": "11:00 AM",
            "status": "scheduled",
        },
        3: {
            "doctor_id": 101,
            "date": "2026-12-06",
            "time_slot": "10:00 AM",
            "status": "scheduled",
        },
    }


def test_doctor_has_conflict_at_same_time():
    appointments = create_appointments()

    result = check_doctor_conflict(
        appointments, 101, "2026-12-05", "10:00 AM"
    )

    assert result is True


def test_no_conflict_for_different_doctor():
    appointments = create_appointments()

    result = check_doctor_conflict(
        appointments, 103, "2026-12-05", "10:00 AM"
    )

    assert result is False


def test_no_conflict_for_different_date():
    appointments = create_appointments()

    result = check_doctor_conflict(
        appointments, 101, "2026-12-07", "10:00 AM"
    )

    assert result is False


def test_no_conflict_for_different_time_slot():
    appointments = create_appointments()

    result = check_doctor_conflict(
        appointments, 101, "2026-12-05", "11:00 AM"
    )

    assert result is False


def test_conflict_for_same_doctor_and_different_appointment():
    appointments = {
        1: {
            "doctor_id": 101,
            "date": "2026-12-05",
            "time_slot": "10:00 AM",
            "status": "scheduled",
        },
        2: {
            "doctor_id": 101,
            "date": "2026-12-05",
            "time_slot": "10:00 AM",
            "status": "confirmed",
        },
    }

    result = check_doctor_conflict(
        appointments, 101, "2026-12-05", "10:00 AM"
    )

    assert result is True


def test_cancelled_appointment_does_not_cause_conflict():
    appointments = {
        1: {
            "doctor_id": 101,
            "date": "2026-12-05",
            "time_slot": "10:00 AM",
            "status": "cancelled",
        }
    }

    result = check_doctor_conflict(
        appointments, 101, "2026-12-05", "10:00 AM"
    )

    assert result is False


def test_scheduled_appointment_causes_conflict():
    appointments = create_appointments()

    result = check_doctor_conflict(
        appointments, 101, "2026-12-05", "10:00 AM"
    )

    assert result is True


def test_confirmed_appointment_causes_conflict():
    appointments = {
        1: {
            "doctor_id": 101,
            "date": "2026-12-05",
            "time_slot": "10:00 AM",
            "status": "confirmed",
        }
    }

    result = check_doctor_conflict(
        appointments, 101, "2026-12-05", "10:00 AM"
    )

    assert result is True


def test_completed_appointment_causes_conflict():
    appointments = {
        1: {
            "doctor_id": 101,
            "date": "2026-12-05",
            "time_slot": "10:00 AM",
            "status": "completed",
        }
    }

    result = check_doctor_conflict(
        appointments, 101, "2026-12-05", "10:00 AM"
    )

    assert result is True


def test_exclude_existing_appointment():
    appointments = create_appointments()

    result = check_doctor_conflict(
        appointments, 101, "2026-12-05", "10:00 AM",
        exclude_id=1
    )

    assert result is False


def test_exclude_appointment_but_another_conflict_exists():
    appointments = {
        1: {
            "doctor_id": 101,
            "date": "2026-12-05",
            "time_slot": "10:00 AM",
            "status": "scheduled",
        },
        2: {
            "doctor_id": 101,
            "date": "2026-12-05",
            "time_slot": "10:00 AM",
            "status": "confirmed",
        },
    }

    result = check_doctor_conflict(
        appointments, 101, "2026-12-05", "10:00 AM",
        exclude_id=1
    )

    assert result is True


def test_exclude_nonexistent_appointment():
    appointments = create_appointments()

    result = check_doctor_conflict(
        appointments, 101, "2026-12-05", "10:00 AM",
        exclude_id=999
    )

    assert result is True


def test_empty_appointments():
    appointments = {}

    result = check_doctor_conflict(
        appointments, 101, "2026-12-05", "10:00 AM"
    )

    assert result is False


def test_multiple_appointments_without_conflict():
    appointments = {
        1: {
            "doctor_id": 101,
            "date": "2026-12-05",
            "time_slot": "09:00 AM",
            "status": "scheduled",
        },
        2: {
            "doctor_id": 102,
            "date": "2026-12-05",
            "time_slot": "10:00 AM",
            "status": "scheduled",
        },
        3: {
            "doctor_id": 101,
            "date": "2026-12-06",
            "time_slot": "10:00 AM",
            "status": "scheduled",
        },
    }

    result = check_doctor_conflict(
        appointments, 101, "2026-12-05", "10:00 AM"
    )

    assert result is False


def test_conflict_with_integer_doctor_id():
    appointments = {
        1: {
            "doctor_id": 101,
            "date": "2026-12-05",
            "time_slot": "10:00 AM",
            "status": "scheduled",
        }
    }

    assert check_doctor_conflict(
        appointments, 101, "2026-12-05", "10:00 AM"
    ) is True


def test_conflict_with_string_doctor_id():
    appointments = {
        1: {
            "doctor_id": "DOC101",
            "date": "2026-12-05",
            "time_slot": "10:00 AM",
            "status": "scheduled",
        }
    }

    assert check_doctor_conflict(
        appointments, "DOC101", "2026-12-05", "10:00 AM"
    ) is True


def test_case_sensitive_time_slot():
    appointments = {
        1: {
            "doctor_id": 101,
            "date": "2026-12-05",
            "time_slot": "10:00 AM",
            "status": "scheduled",
        }
    }

    result = check_doctor_conflict(
        appointments, 101, "2026-12-05", "10:00 am"
    )

    assert result is False


def test_case_sensitive_status():
    appointments = {
        1: {
            "doctor_id": 101,
            "date": "2026-12-05",
            "time_slot": "10:00 AM",
            "status": "Cancelled",
        }
    }

    result = check_doctor_conflict(
        appointments, 101, "2026-12-05", "10:00 AM"
    )

    assert result is True


@pytest.mark.parametrize(
    "status",
    ["scheduled", "confirmed", "completed", "pending", "in_progress"]
)
def test_non_cancelled_status_causes_conflict(status):
    appointments = {
        1: {
            "doctor_id": 101,
            "date": "2026-12-05",
            "time_slot": "10:00 AM",
            "status": status,
        }
    }

    result = check_doctor_conflict(
        appointments, 101, "2026-12-05", "10:00 AM"
    )

    assert result is True


@pytest.mark.parametrize(
    "status",
    ["cancelled"]
)
def test_cancelled_status_does_not_cause_conflict(status):
    appointments = {
        1: {
            "doctor_id": 101,
            "date": "2026-12-05",
            "time_slot": "10:00 AM",
            "status": status,
        }
    }

    result = check_doctor_conflict(
        appointments, 101, "2026-12-05", "10:00 AM"
    )

    assert result is False


def test_none_doctor_id():
    appointments = {
        1: {
            "doctor_id": None,
            "date": "2026-12-05",
            "time_slot": "10:00 AM",
            "status": "scheduled",
        }
    }

    assert check_doctor_conflict(
        appointments, None, "2026-12-05", "10:00 AM"
    ) is True


def test_none_date():
    appointments = {
        1: {
            "doctor_id": 101,
            "date": None,
            "time_slot": "10:00 AM",
            "status": "scheduled",
        }
    }

    assert check_doctor_conflict(
        appointments, 101, None, "10:00 AM"
    ) is True


def test_none_time_slot():
    appointments = {
        1: {
            "doctor_id": 101,
            "date": "2026-12-05",
            "time_slot": None,
            "status": "scheduled",
        }
    }

    assert check_doctor_conflict(
        appointments, 101, "2026-12-05", None
    ) is True


def test_invalid_empty_appointments():
    with pytest.raises(AttributeError):
        check_doctor_conflict(
            None, 101, "2026-12-05", "10:00 AM"
        )


def test_invalid_appointments_list():
    with pytest.raises(AttributeError):
        check_doctor_conflict(
            [], 101, "2026-12-05", "10:00 AM"
        )


def test_missing_doctor_id_key():
    appointments = {
        1: {
            "date": "2026-12-05",
            "time_slot": "10:00 AM",
            "status": "scheduled",
        }
    }

    with pytest.raises(KeyError):
        check_doctor_conflict(
            appointments, 101, "2026-12-05", "10:00 AM"
        )


def test_missing_date_key():
    appointments = {
        1: {
            "doctor_id": 101,
            "time_slot": "10:00 AM",
            "status": "scheduled",
        }
    }

    with pytest.raises(KeyError):
        check_doctor_conflict(
            appointments, 101, "2026-12-05", "10:00 AM"
        )


def test_missing_time_slot_key():
    appointments = {
        1: {
            "doctor_id": 101,
            "date": "2026-12-05",
            "status": "scheduled",
        }
    }

    with pytest.raises(KeyError):
        check_doctor_conflict(
            appointments, 101, "2026-12-05", "10:00 AM"
        )


def test_missing_status_key():
    appointments = {
        1: {
            "doctor_id": 101,
            "date": "2026-12-05",
            "time_slot": "10:00 AM",
        }
    }

    with pytest.raises(KeyError):
        check_doctor_conflict(
            appointments, 101, "2026-12-05", "10:00 AM"
        )


def test_appointments_are_not_modified():
    appointments = create_appointments()
    original = {
        key: value.copy()
        for key, value in appointments.items()
    }

    check_doctor_conflict(
        appointments, 101, "2026-12-05", "10:00 AM"
    )

    assert appointments == original
