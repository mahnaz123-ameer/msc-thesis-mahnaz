import pytest
from examination import has_room_conflict


def test_no_exams():
    """Test when the exams dictionary is empty."""
    exams = {}
    assert has_room_conflict(exams, "Room 101", "2023-11-01", 120) is False


def test_no_conflict_different_room():
    """Test when the room is different on the same date."""
    exams = {
        "Math": {"room": "Room 101", "date": "2023-11-01", "duration": 120}
    }
    assert has_room_conflict(exams, "Room 102", "2023-11-01", 90) is False


def test_no_conflict_different_date():
    """Test when the date is different in the same room."""
    exams = {
        "Math": {"room": "Room 101", "date": "2023-11-01", "duration": 120}
    }
    assert has_room_conflict(exams, "Room 101", "2023-11-02", 90) is False


def test_conflict_exact_match():
    """Test when both room and date match an existing exam."""
    exams = {
        "Math": {"room": "Room 101", "date": "2023-11-01", "duration": 120}
    }
    assert has_room_conflict(exams, "Room 101", "2023-11-01", 90) is True


def test_conflict_multiple_exams_second_matches():
    """Test multiple exams where a later exam causes the conflict."""
    exams = {
        "Math": {"room": "Room 101", "date": "2023-11-01", "duration": 120},
        "Physics": {"room": "Room 102", "date": "2023-11-01", "duration": 90},
        "Chemistry": {"room": "Room 103", "date": "2023-11-05", "duration": 60}
    }
    assert has_room_conflict(exams, "Room 103", "2023-11-05", 120) is True


def test_different_duration_same_room_and_date():
    """Test that a conflict is detected regardless of the new exam's duration."""
    exams = {
        "Math": {"room": "Auditorium A", "date": "2023-12-10", "duration": 180}
    }
    assert has_room_conflict(exams, "Auditorium A", "2023-12-10", 30) is True
