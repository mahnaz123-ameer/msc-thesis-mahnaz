import pytest

from appointment import get_available_slots


def create_appointments():
    return {
        1: {
            "doctor_id": 101,
            "date": "2026-12-05",
            "time_slot": "09:00 AM",
            "status": "scheduled",
        },
        2: {
            "doctor_id": 101,
            "date": "2026-12-05",
            "time_slot": "10:00 AM",
            "status": "confirmed",
        },
        3: {
            "doctor_id": 102,
            "date": "2026-12-05",
            "time_slot": "11:00 AM",
            "status": "scheduled",
        },
        4: {
            "doctor_id": 101,
            "date": "2026-12-06",
            "time_slot": "12:00 PM",
            "status": "scheduled",
        },
    }


def test_get_available_slots_successfully():
    appointments = create_appointments()
    all_slots = ["09:00 AM", "10:00 AM", "11:00 AM", "12:00 PM"]

    result = get_available_slots(
        appointments, 101, "2026-12-05", all_slots
    )

    assert result == ["11:00 AM", "12:00 PM"]


def test_get_available_slots_with_no_appointments():
    appointments = {}
    all_slots = ["09:00 AM", "10:00 AM", "11:00 AM"]

    result = get_available_slots(
        appointments, 101, "2026-12-05", all_slots
    )

    assert result == all_slots


def test_get_available_slots_when_all_slots_are_booked():
    appointments = {
        1: {
            "doctor_id": 101,
            "date": "2026-12-05",
            "time_slot": "09:00 AM",
            "status": "scheduled",
        },
        2: {
            "doctor_id": 101,
            "date": "2026-12-05",
            "time_slot": "10:00 AM",
            "status": "confirmed",
        },
    }
    all_slots = ["09:00 AM", "10:00 AM"]

    result = get_available_slots(
        appointments, 101, "2026-12-05", all_slots
    )

    assert result == []


def test_get_available_slots_when_no_slots_are_booked():
    appointments = {
        1: {
            "doctor_id": 102,
            "date": "2026-12-05",
            "time_slot": "09:00 AM",
            "status": "scheduled",
        }
    }
    all_slots = ["09:00 AM", "10:00 AM"]

    result = get_available_slots(
        appointments, 101, "2026-12-05", all_slots
    )

    assert result == all_slots


def test_get_available_slots_ignores_other_doctors():
    appointments = create_appointments()
    all_slots = ["09:00 AM", "10:00 AM", "11:00 AM"]

    result = get_available_slots(
        appointments, 102, "2026-12-05", all_slots
    )

    assert result == ["09:00 AM", "10:00 AM"]


def test_get_available_slots_ignores_other_dates():
    appointments = create_appointments()
    all_slots = ["09:00 AM", "10:00 AM", "12:00 PM"]

    result = get_available_slots(
        appointments, 101, "2026-12-06", all_slots
    )

    assert result == ["09:00 AM", "10:00 AM"]


def test_cancelled_appointment_does_not_block_slot():
    appointments = {
        1: {
            "doctor_id": 101,
            "date": "2026-12-05",
            "time_slot": "09:00 AM",
            "status": "cancelled",
        }
    }
    all_slots = ["09:00 AM", "10:00 AM"]

    result = get_available_slots(
        appointments, 101, "2026-12-05", all_slots
    )

    assert result == ["09:00 AM", "10:00 AM"]


def test_scheduled_appointment_blocks_slot():
    appointments = {
        1: {
            "doctor_id": 101,
            "date": "2026-12-05",
            "time_slot": "09:00 AM",
            "status": "scheduled",
        }
    }
    all_slots = ["09:00 AM", "10:00 AM"]

    result = get_available_slots(
        appointments, 101, "2026-12-05", all_slots
    )

    assert result == ["10:00 AM"]


def test_confirmed_appointment_blocks_slot():
    appointments = {
        1: {
            "doctor_id": 101,
            "date": "2026-12-05",
            "time_slot": "09:00 AM",
            "status": "confirmed",
        }
    }
    all_slots = ["09:00 AM", "10:00 AM"]

    result = get_available_slots(
        appointments, 101, "2026-12-05", all_slots
    )

    assert result == ["10:00 AM"]


def test_completed_appointment_blocks_slot():
    appointments = {
        1: {
            "doctor_id": 101,
            "date": "2026-12-05",
            "time_slot": "09:00 AM",
            "status": "completed",
        }
    }
    all_slots = ["09:00 AM", "10:00 AM"]

    result = get_available_slots(
        appointments, 101, "2026-12-05", all_slots
    )

    assert result == ["10:00 AM"]


def test_multiple_cancelled_appointments_do_not_block_slots():
    appointments = {
        1: {
            "doctor_id": 101,
            "date": "2026-12-05",
            "time_slot": "09:00 AM",
            "status": "cancelled",
        },
        2: {
            "doctor_id": 101,
            "date": "2026-12-05",
            "time_slot": "10:00 AM",
            "status": "cancelled",
        },
    }
    all_slots = ["09:00 AM", "10:00 AM", "11:00 AM"]

    result = get_available_slots(
        appointments, 101, "2026-12-05", all_slots
    )

    assert result == all_slots


def test_multiple_appointments_with_same_time_slot():
    appointments = {
        1: {
            "doctor_id": 101,
            "date": "2026-12-05",
            "time_slot": "09:00 AM",
            "status": "scheduled",
        },
        2: {
            "doctor_id": 101,
            "date": "2026-12-05",
            "time_slot": "09:00 AM",
            "status": "confirmed",
        },
    }
    all_slots = ["09:00 AM", "10:00 AM"]

    result = get_available_slots(
        appointments, 101, "2026-12-05", all_slots
    )

    assert result == ["10:00 AM"]


def test_empty_all_slots():
    appointments = create_appointments()

    result = get_available_slots(
        appointments, 101, "2026-12-05", []
    )

    assert result == []


def test_empty_appointments_and_empty_slots():
    result = get_available_slots({}, 101, "2026-12-05", [])

    assert result == []


def test_available_slots_preserve_original_order():
    appointments = {
        1: {
            "doctor_id": 101,
            "date": "2026-12-05",
            "time_slot": "10:00 AM",
            "status": "scheduled",
        }
    }
    all_slots = [
        "12:00 PM",
        "09:00 AM",
        "11:00 AM",
        "10:00 AM",
    ]

    result = get_available_slots(
        appointments, 101, "2026-12-05", all_slots
    )

    assert result == ["12:00 PM", "09:00 AM", "11:00 AM"]


def test_original_all_slots_list_is_not_modified():
    appointments = create_appointments()
    all_slots = ["09:00 AM", "10:00 AM", "11:00 AM"]
    original_slots = all_slots.copy()

    get_available_slots(
        appointments, 101, "2026-12-05", all_slots
    )

    assert all_slots == original_slots


def test_original_appointments_are_not_modified():
    appointments = create_appointments()
    original_appointments = {
        key: value.copy()
        for key, value in appointments.items()
    }

    get_available_slots(
        appointments, 101, "2026-12-05",
        ["09:00 AM", "10:00 AM", "11:00 AM"]
    )

    assert appointments == original_appointments


def test_get_available_slots_with_string_doctor_id():
    appointments = {
        1: {
            "doctor_id": "DOC101",
            "date": "2026-12-05",
            "time_slot": "09:00 AM",
            "status": "scheduled",
        }
    }
    all_slots = ["09:00 AM", "10:00 AM"]

    result = get_available_slots(
        appointments, "DOC101", "2026-12-05", all_slots
    )

    assert result == ["10:00 AM"]


def test_get_available_slots_with_integer_doctor_id():
    appointments = create_appointments()
    all_slots = ["09:00 AM", "10:00 AM", "11:00 AM"]

    result = get_available_slots(
        appointments, 101, "2026-12-05", all_slots
    )

    assert result == ["11:00 AM"]


def test_get_available_slots_with_none_doctor_id():
    appointments = {
        1: {
            "doctor_id": None,
            "date": "2026-12-05",
            "time_slot": "09:00 AM",
            "status": "scheduled",
        }
    }

    result = get_available_slots(
        appointments, None, "2026-12-05", ["09:00 AM", "10:00 AM"]
    )

    assert result == ["10:00 AM"]


def test_get_available_slots_with_none_date():
    appointments = {
        1: {
            "doctor_id": 101,
            "date": None,
            "time_slot": "09:00 AM",
            "status": "scheduled",
        }
    }

    result = get_available_slots(
        appointments, 101, None, ["09:00 AM", "10:00 AM"]
    )

    assert result == ["10:00 AM"]


def test_get_available_slots_with_none_time_slot():
    appointments = {
        1: {
            "doctor_id": 101,
            "date": "2026-12-05",
            "time_slot": None,
            "status": "scheduled",
        }
    }

    result = get_available_slots(
        appointments, 101, "2026-12-05", [None, "10:00 AM"]
    )

    assert result == ["10:00 AM"]


def test_get_available_slots_with_case_sensitive_status():
    appointments = {
        1: {
            "doctor_id": 101,
            "date": "2026-12-05",
            "time_slot": "09:00 AM",
            "status": "Cancelled",
        }
    }

    result = get_available_slots(
        appointments, 101, "2026-12-05", ["09:00 AM", "10:00 AM"]
    )

    assert result == ["10:00 AM"]


@pytest.mark.parametrize(
    "status",
    ["scheduled", "confirmed", "completed", "pending", "in_progress"]
)
def test_non_cancelled_status_blocks_slot(status):
    appointments = {
        1: {
            "doctor_id": 101,
            "date": "2026-12-05",
            "time_slot": "09:00 AM",
            "status": status,
        }
    }

    result = get_available_slots(
        appointments, 101, "2026-12-05", ["09:00 AM", "10:00 AM"]
    )

    assert result == ["10:00 AM"]


def test_cancelled_status_does_not_block_slot():
    appointments = {
        1: {
            "doctor_id": 101,
            "date": "2026-12-05",
            "time_slot": "09:00 AM",
            "status": "cancelled",
        }
    }

    result = get_available_slots(
        appointments, 101, "2026-12-05", ["09:00 AM", "10:00 AM"]
    )

    assert result == ["09:00 AM", "10:00 AM"]


def test_invalid_none_appointments():
    with pytest.raises(AttributeError):
        get_available_slots(
            None, 101, "2026-12-05", ["09:00 AM"]
        )


def test_invalid_list_appointments():
    with pytest.raises(AttributeError):
        get_available_slots(
            [], 101, "2026-12-05", ["09:00 AM"]
        )


def test_invalid_none_all_slots():
    with pytest.raises(TypeError):
        get_available_slots(
            {}, 101, "2026-12-05", None
        )


def test_invalid_appointment_missing_doctor_id():
    appointments = {
        1: {
            "date": "2026-12-05",
            "time_slot": "09:00 AM",
            "status": "scheduled",
        }
    }

    with pytest.raises(KeyError):
        get_available_slots(
            appointments, 101, "2026-12-05", ["09:00 AM"]
        )


def test_invalid_appointment_missing_date():
    appointments = {
        1: {
            "doctor_id": 101,
            "time_slot": "09:00 AM",
            "status": "scheduled",
        }
    }

    with pytest.raises(KeyError):
        get_available_slots(
            appointments, 101, "2026-12-05", ["09:00 AM"]
        )


def test_invalid_appointment_missing_time_slot():
    appointments = {
        1: {
            "doctor_id": 101,
            "date": "2026-12-05",
            "status": "scheduled",
        }
    }

    with pytest.raises(KeyError):
        get_available_slots(
            appointments, 101, "2026-12-05", ["09:00 AM"]
        )


def test_invalid_appointment_missing_status():
    appointments = {
        1: {
            "doctor_id": 101,
            "date": "2026-12-05",
            "time_slot": "09:00 AM",
        }
    }

    with pytest.raises(KeyError):
        get_available_slots(
            appointments, 101, "2026-12-05", ["09:00 AM"]
        )
