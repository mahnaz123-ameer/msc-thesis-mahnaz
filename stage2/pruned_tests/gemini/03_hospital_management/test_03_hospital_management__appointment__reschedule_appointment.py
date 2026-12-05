import pytest
from unittest.mock import patch
from appointment import reschedule_appointment


@pytest.fixture
def sample_appointments():
    return {
        "appt_1": {
            "doctor_id": "doc_1",
            "date": "2023-10-01",
            "time_slot": "10:00",
            "status": "scheduled"
        },
        "appt_2": {
            "doctor_id": "doc_1",
            "date": "2023-10-01",
            "time_slot": "11:00",
            "status": "completed"
        },
        "appt_3": {
            "doctor_id": "doc_2",
            "date": "2023-10-02",
            "time_slot": "14:00",
            "status": "scheduled"
        }
    }


def test_reschedule_success(sample_appointments):
    with patch("appointment.check_doctor_conflict", return_value=False):
        success, message = reschedule_appointment(
            sample_appointments, "appt_1", "2023-10-03", "09:00"
        )
        
        assert success is True
        assert message == "Appointment rescheduled"
        assert sample_appointments["appt_1"]["date"] == "2023-10-03"
        assert sample_appointments["appt_1"]["time_slot"] == "09:00"
        assert sample_appointments["appt_1"]["status"] == "rescheduled"


def test_reschedule_appointment_not_found(sample_appointments):
    success, message = reschedule_appointment(
        sample_appointments, "non_existent", "2023-10-03", "09:00"
    )
    
    assert success is False
    assert message == "Appointment not found"


def test_reschedule_completed_appointment(sample_appointments):
    success, message = reschedule_appointment(
        sample_appointments, "appt_2", "2023-10-03", "09:00"
    )
    
    assert success is False
    assert message == "Cannot reschedule completed appointment"


def test_reschedule_doctor_conflict(sample_appointments):
    with patch("appointment.check_doctor_conflict", return_value=True) as mock_conflict:
        success, message = reschedule_appointment(
            sample_appointments, "appt_1", "2023-10-02", "14:00"
        )
        
        assert success is False
        assert message == "Doctor not available at new time"
        mock_conflict.assert_called_once_with(
            sample_appointments, "doc_1", "2023-10-02", "14:00", exclude_id="appt_1"
        )
