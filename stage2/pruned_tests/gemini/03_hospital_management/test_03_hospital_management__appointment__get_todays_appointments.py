import pytest
from appointment import get_todays_appointments


def test_get_todays_appointments_normal():
    """Test filtering appointments for today when some match and some do not."""
    appointments = {
        "1": {"patient": "Alice", "date": "2023-10-15"},
        "2": {"patient": "Bob", "date": "2023-10-16"},
        "3": {"patient": "Charlie", "date": "2023-10-15"},
    }
    today = "2023-10-15"
    
    result = get_todays_appointments(appointments, today)
    
    expected = {
        "1": {"patient": "Alice", "date": "2023-10-15"},
        "3": {"patient": "Charlie", "date": "2023-10-15"},
    }
    assert result == expected


def test_get_todays_appointments_all_match():
    """Test when all appointments match today's date."""
    appointments = {
        "1": {"patient": "Alice", "date": "2023-10-15"},
        "2": {"patient": "Bob", "date": "2023-10-15"},
    }
    today = "2023-10-15"
    
    result = get_todays_appointments(appointments, today)
    
    assert result == appointments


def test_get_todays_appointments_none_match():
    """Test when no appointments match today's date."""
    appointments = {
        "1": {"patient": "Alice", "date": "2023-10-16"},
        "2": {"patient": "Bob", "date": "2023-10-17"},
    }
    today = "2023-10-15"
    
    result = get_todays_appointments(appointments, today)
    
    assert result == {}


def test_get_todays_appointments_empty_input():
    """Test with an empty appointments dictionary."""
    appointments = {}
    today = "2023-10-15"
    
    result = get_todays_appointments(appointments, today)
    
    assert result == {}


def test_get_todays_appointments_missing_date_key():
    """Test edge case where an appointment dictionary is missing the 'date' key."""
    appointments = {
        "1": {"patient": "Alice"},  # Missing 'date'
        "2": {"patient": "Bob", "date": "2023-10-15"},
    }
    today = "2023-10-15"
    
    with pytest.raises(KeyError):
        get_todays_appointments(appointments, today)
