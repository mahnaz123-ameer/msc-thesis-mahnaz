import pytest
from appointment import count_no_shows


def make_appointments():
    return {
        "A1": {"doctor_id": "D1", "status": "no_show"},
        "A2": {"doctor_id": "D1", "status": "no_show"},
        "A3": {"doctor_id": "D1", "status": "completed"},
        "A4": {"doctor_id": "D2", "status": "no_show"},
        "A5": {"doctor_id": "D2", "status": "scheduled"},
    }


def test_counts_no_shows_for_doctor():
    assert count_no_shows(make_appointments(), "D1") == 2


def test_counts_single_no_show_for_other_doctor():
    assert count_no_shows(make_appointments(), "D2") == 1


def test_doctor_without_no_shows_returns_zero():
    appts = {"A1": {"doctor_id": "D3", "status": "completed"},
             "A2": {"doctor_id": "D3", "status": "scheduled"}}
    assert count_no_shows(appts, "D3") == 0


def test_unknown_doctor_returns_zero():
    assert count_no_shows(make_appointments(), "D99") == 0


def test_empty_appointments_returns_zero():
    assert count_no_shows({}, "D1") == 0


def test_status_match_is_exact():
    appts = {
        "A1": {"doctor_id": "D1", "status": "No_Show"},
        "A2": {"doctor_id": "D1", "status": "no-show"},
        "A3": {"doctor_id": "D1", "status": "noshow"},
    }
    assert count_no_shows(appts, "D1") == 0


def test_does_not_modify_input():
    appts = make_appointments()
    before = {k: dict(v) for k, v in appts.items()}
    count_no_shows(appts, "D1")
    assert appts == before


def test_missing_status_key_for_matching_doctor_raises():
    appts = {"A1": {"doctor_id": "D1"}}
    with pytest.raises(KeyError):
        count_no_shows(appts, "D1")


def test_missing_status_key_for_other_doctor_is_ignored():
    appts = {"A1": {"doctor_id": "D2"}, "A2": {"doctor_id": "D1", "status": "no_show"}}
    assert count_no_shows(appts, "D1") == 1


def test_missing_doctor_id_key_raises():
    with pytest.raises(KeyError):
        count_no_shows({"A1": {"status": "no_show"}}, "D1")


def test_none_appointments_raises():
    with pytest.raises(AttributeError):
        count_no_shows(None, "D1")
