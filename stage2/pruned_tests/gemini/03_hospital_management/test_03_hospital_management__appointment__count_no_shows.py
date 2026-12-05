import pytest
from appointment import count_no_shows


def test_count_no_shows_normal():
    appointments = {
        "1": {"doctor_id": "doc1", "status": "no_show"},
        "2": {"doctor_id": "doc1", "status": "attended"},
        "3": {"doctor_id": "doc2", "status": "no_show"},
        "4": {"doctor_id": "doc1", "status": "no_show"},
    }
    assert count_no_shows(appointments, "doc1") == 2


def test_count_no_shows_none_found():
    appointments = {
        "1": {"doctor_id": "doc1", "status": "attended"},
        "2": {"doctor_id": "doc2", "status": "no_show"},
    }
    assert count_no_shows(appointments, "doc1") == 0


def test_count_no_shows_empty_appointments():
    appointments = {}
    assert count_no_shows(appointments, "doc1") == 0


def test_count_no_shows_doctor_id_not_present():
    appointments = {
        "1": {"doctor_id": "doc2", "status": "no_show"},
        "2": {"doctor_id": "doc3", "status": "no_show"},
    }
    assert count_no_shows(appointments, "doc1") == 0


def test_count_no_shows_case_sensitivity():
    appointments = {
        "1": {"doctor_id": "doc1", "status": "No_Show"},
        "2": {"doctor_id": "doc1", "status": "no_show"},
    }
    # Assuming exact string match is required ("no_show")
    assert count_no_shows(appointments, "doc1") == 1


def test_count_no_shows_missing_keys_raises_key_error():
    appointments = {
        "1": {"status": "no_show"},  # missing "doctor_id"
    }
    with pytest.raises(KeyError):
        count_no_shows(appointments, "doc1")
