import pytest
from appointment import mark_no_show


def test_mark_no_show_success():
    appointments = {
        "1": {"status": "scheduled"}
    }
    success, message = mark_no_show(appointments, "1")
    assert success is True
    assert message == "Marked as no-show"
    assert appointments["1"]["status"] == "no_show"


def test_mark_no_show_not_found():
    appointments = {
        "1": {"status": "scheduled"}
    }
    success, message = mark_no_show(appointments, "999")
    assert success is False
    assert message == "Appointment not found"


@pytest.mark.parametrize("invalid_status", ["completed", "cancelled"])
def test_mark_no_show_invalid_status_transition(invalid_status):
    appointments = {
        "1": {"status": invalid_status}
    }
    success, message = mark_no_show(appointments, "1")
    assert success is False
    assert message == "Invalid status transition"
    assert appointments["1"]["status"] == invalid_status


