from appointment import get_upcoming_appointments


def test_get_upcoming_appointments_normal():
    appointments = {
        "1": {"status": "scheduled", "date": "2023-10-15"},
        "2": {"status": "scheduled", "date": "2023-10-20"},
        "3": {"status": "completed", "date": "2023-10-25"},
    }
    today = "2023-10-18"
    
    result = get_upcoming_appointments(appointments, today)
    
    expected = {
        "2": {"status": "scheduled", "date": "2023-10-20"}
    }
    assert result == expected


def test_get_upcoming_appointments_inclusive_today():
    appointments = {
        "1": {"status": "scheduled", "date": "2023-10-18"},
        "2": {"status": "scheduled", "date": "2023-10-19"},
    }
    today = "2023-10-18"
    
    result = get_upcoming_appointments(appointments, today)
    
    expected = {
        "1": {"status": "scheduled", "date": "2023-10-18"},
        "2": {"status": "scheduled", "date": "2023-10-19"},
    }
    assert result == expected


def test_get_upcoming_appointments_past_dates():
    appointments = {
        "1": {"status": "scheduled", "date": "2023-10-10"},
        "2": {"status": "scheduled", "date": "2023-10-15"},
    }
    today = "2023-10-18"
    
    result = get_upcoming_appointments(appointments, today)
    
    assert result == {}


def test_get_upcoming_appointments_different_statuses():
    appointments = {
        "1": {"status": "cancelled", "date": "2023-10-20"},
        "2": {"status": "completed", "date": "2023-10-20"},
        "3": {"status": "no-show", "date": "2023-10-20"},
        "4": {"status": "scheduled", "date": "2023-10-20"},
    }
    today = "2023-10-18"
    
    result = get_upcoming_appointments(appointments, today)
    
    expected = {
        "4": {"status": "scheduled", "date": "2023-10-20"}
    }
    assert result == expected


def test_get_upcoming_appointments_empty_dict():
    appointments = {}
    today = "2023-10-18"
    
    result = get_upcoming_appointments(appointments, today)
    
    assert result == {}
