import pytest
from appointment import mark_no_show


def make_appointments():
    return {
        "A1": {"doctor_id": "D1", "status": "scheduled"},
        "A2": {"doctor_id": "D1", "status": "completed"},
        "A3": {"doctor_id": "D2", "status": "cancelled"},
        "A4": {"doctor_id": "D2", "status": "rescheduled"},
        "A5": {"doctor_id": "D2", "status": "no_show"},
    }


def test_marks_scheduled_as_no_show():
    appts = make_appointments()
    assert mark_no_show(appts, "A1") == (True, "Marked as no-show")
    assert appts["A1"]["status"] == "no_show"


def test_marks_rescheduled_as_no_show():
    appts = make_appointments()
    ok, msg = mark_no_show(appts, "A4")
    assert ok is True
    assert appts["A4"]["status"] == "no_show"


def test_already_no_show_stays_no_show():
    appts = make_appointments()
    assert mark_no_show(appts, "A5") == (True, "Marked as no-show")
    assert appts["A5"]["status"] == "no_show"


def test_completed_cannot_be_marked():
    appts = make_appointments()
    assert mark_no_show(appts, "A2") == (False, "Invalid status transition")
    assert appts["A2"]["status"] == "completed"


def test_cancelled_cannot_be_marked():
    appts = make_appointments()
    assert mark_no_show(appts, "A3") == (False, "Invalid status transition")
    assert appts["A3"]["status"] == "cancelled"


def test_unknown_appointment():
    appts = make_appointments()
    assert mark_no_show(appts, "A99") == (False, "Appointment not found")


def test_empty_appointments():
    assert mark_no_show({}, "A1") == (False, "Appointment not found")


def test_none_id_not_found():
    assert mark_no_show(make_appointments(), None) == (False, "Appointment not found")


def test_only_target_is_modified():
    appts = make_appointments()
    mark_no_show(appts, "A1")
    assert appts["A4"]["status"] == "rescheduled"
    assert appts["A2"]["status"] == "completed"


def test_other_fields_unchanged():
    appts = make_appointments()
    mark_no_show(appts, "A1")
    assert appts["A1"]["doctor_id"] == "D1"


def test_returns_tuple():
    result = mark_no_show(make_appointments(), "A1")
    assert isinstance(result, tuple) and len(result) == 2


def test_missing_status_key_raises():
    with pytest.raises(KeyError):
        mark_no_show({"A1": {"doctor_id": "D1"}}, "A1")


def test_none_appointments_raises():
    with pytest.raises(TypeError):
        mark_no_show(None, "A1")
