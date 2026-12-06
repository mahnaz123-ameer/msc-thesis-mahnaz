import pytest
from appointment import get_appointments_by_status

def test_get_appointments_by_status_normal():
    appointments = {
        1: {"patient": "Alice", "status": "scheduled"},
        2: {"patient": "Bob", "status": "completed"},
        3: {"patient": "Charlie", "status": "scheduled"}
    }
    result = get_appointments_by_status(appointments, "scheduled")
    expected = {
        1: {"patient": "Alice", "status": "scheduled"},
        3: {"patient": "Charlie", "status": "scheduled"}
    }
    assert result == expected

def test_get_appointments_by_status_no_match():
    appointments = {
        1: {"patient": "Alice", "status": "scheduled"},
        2: {"patient": "Bob", "status": "completed"}
    }
    result = get_appointments_by_status(appointments, "cancelled")
    assert result == {}

def test_get_appointments_by_status_empty_dict():
    appointments = {}
    result = get_appointments_by_status(appointments, "scheduled")
    assert result == {}

def test_get_appointments_by_status_case_sensitivity():
    appointments = {
        1: {"patient": "Alice", "status": "Scheduled"},
        2: {"patient": "Bob", "status": "scheduled"}
    }
    result = get_appointments_by_status(appointments, "scheduled")
    expected = {
        2: {"patient": "Bob", "status": "scheduled"}
    }
    assert result == expected

def test_get_appointments_by_status_missing_status_key():
    appointments = {
        1: {"patient": "Alice", "status": "scheduled"},
        2: {"patient": "Bob"}  # Missing 'status' key
    }
    with pytest.raises(KeyError):
        get_appointments_by_status(appointments, "scheduled")
