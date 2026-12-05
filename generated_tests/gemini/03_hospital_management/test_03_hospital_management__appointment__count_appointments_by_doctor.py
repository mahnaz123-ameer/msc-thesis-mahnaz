import pytest
from appointment import count_appointments_by_doctor


def test_count_appointments_normal():
    # Normal case with multiple appointments matching and not matching
    appointments = {
        "1": {"doctor_id": "doc1", "patient_id": "p1"},
        "2": {"doctor_id": "doc2", "patient_id": "p2"},
        "3": {"doctor_id": "doc1", "patient_id": "p3"},
    }
    assert count_appointments_by_doctor(appointments, "doc1") == 2
    assert count_appointments_by_doctor(appointments, "doc2") == 1


def test_count_appointments_none_matching():
    # Doctor ID exists in system, but has no appointments
    appointments = {
        "1": {"doctor_id": "doc1", "patient_id": "p1"},
        "2": {"doctor_id": "doc2", "patient_id": "p2"},
    }
    assert count_appointments_by_doctor(appointments, "doc3") == 0


def test_count_appointments_empty_dict():
    # Edge case: empty appointments dictionary
    appointments = {}
    assert count_appointments_by_doctor(appointments, "doc1") == 0


def test_count_appointments_case_sensitivity():
    # Edge case: doctor_id matching should be exact (case-sensitive)
    appointments = {
        "1": {"doctor_id": "Doc1", "patient_id": "p1"},
    }
    assert count_appointments_by_doctor(appointments, "doc1") == 0
    assert count_appointments_by_doctor(appointments, "Doc1") == 1


def test_count_appointments_none_doctor_id():
    # Edge case: searching for None when doctor_id might be None
    appointments = {
        "1": {"doctor_id": None, "patient_id": "p1"},
        "2": {"doctor_id": "doc1", "patient_id": "p2"},
    }
    assert count_appointments_by_doctor(appointments, None) == 1


def test_count_appointments_invalid_appointment_structure():
    # Invalid input: appointment dictionary missing 'doctor_id' key
    appointments = {
        "1": {"patient_id": "p1"},
    }
    with pytest.raises(KeyError):
        count_appointments_by_doctor(appointments, "doc1")


def test_count_appointments_invalid_appointments_type():
    # Invalid input: appointments is not a dictionary (e.g., list)
    appointments = [
        {"doctor_id": "doc1", "patient_id": "p1"},
    ]
    with pytest.raises(AttributeError):
        count_appointments_by_doctor(appointments, "doc1")
