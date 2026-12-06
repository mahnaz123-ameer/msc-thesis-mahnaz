import pytest
from appointment import get_doctor_appointments


@pytest.fixture
def sample_appointments():
    return {
        "a1": {"doctor_id": "doc1", "date": "2023-10-01", "patient_id": "p1"},
        "a2": {"doctor_id": "doc2", "date": "2023-10-01", "patient_id": "p2"},
        "a3": {"doctor_id": "doc1", "date": "2023-10-02", "patient_id": "p3"},
        "a4": {"doctor_id": "doc1", "date": "2023-10-01", "patient_id": "p4"},
    }


def test_get_doctor_appointments_by_doctor_only(sample_appointments):
    """Test retrieving appointments for a specific doctor without date filtering."""
    result = get_doctor_appointments(sample_appointments, "doc1")
    expected = {
        "a1": {"doctor_id": "doc1", "date": "2023-10-01", "patient_id": "p1"},
        "a3": {"doctor_id": "doc1", "date": "2023-10-02", "patient_id": "p3"},
        "a4": {"doctor_id": "doc1", "date": "2023-10-01", "patient_id": "p4"},
    }
    assert result == expected


def test_get_doctor_appointments_by_doctor_and_date(sample_appointments):
    """Test retrieving appointments for a specific doctor filtered by a specific date."""
    result = get_doctor_appointments(sample_appointments, "doc1", date="2023-10-01")
    expected = {
        "a1": {"doctor_id": "doc1", "date": "2023-10-01", "patient_id": "p1"},
        "a4": {"doctor_id": "doc1", "date": "2023-10-01", "patient_id": "p4"},
    }
    assert result == expected


def test_get_doctor_appointments_no_matching_doctor(sample_appointments):
    """Test retrieving appointments for a doctor ID that does not exist."""
    result = get_doctor_appointments(sample_appointments, "doc_nonexistent")
    assert result == {}


def test_get_doctor_appointments_no_matching_date(sample_appointments):
    """Test retrieving appointments for an existing doctor but on a date with no appointments."""
    result = get_doctor_appointments(sample_appointments, "doc1", date="2025-01-01")
    assert result == {}


def test_get_doctor_appointments_empty_appointments():
    """Test passing an empty dictionary of appointments."""
    result = get_doctor_appointments({}, "doc1", date="2023-10-01")
    assert result == {}


def test_get_doctor_appointments_date_none_explicit(sample_appointments):
    """Test explicitly passing None for the date parameter."""
    result = get_doctor_appointments(sample_appointments, "doc2", date=None)
    expected = {
        "a2": {"doctor_id": "doc2", "date": "2023-10-01", "patient_id": "p2"},
    }
    assert result == expected
