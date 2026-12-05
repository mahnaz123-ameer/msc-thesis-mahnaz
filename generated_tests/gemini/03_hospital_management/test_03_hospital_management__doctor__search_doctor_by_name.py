import pytest
from doctor import search_doctor_by_name


def test_exact_and_partial_match():
    doctors = {
        "D1": {"name": "Dr. John Smith"},
        "D2": {"name": "Dr. Jane Doe"},
        "D3": {"name": "Dr. Emily Smithson"},
    }
    result = search_doctor_by_name(doctors, "Smith")
    assert result == {
        "D1": {"name": "Dr. John Smith"},
        "D3": {"name": "Dr. Emily Smithson"},
    }


def test_case_insensitive_search():
    doctors = {
        "D1": {"name": "Dr. Alice Brown"},
        "D2": {"name": "Dr. Bob White"},
    }
    assert search_doctor_by_name(doctors, "ALICE") == {
        "D1": {"name": "Dr. Alice Brown"},
    }


def test_no_match_returns_empty():
    doctors = {"D1": {"name": "Dr. Alice Brown"}}
    assert search_doctor_by_name(doctors, "Zebra") == {}


def test_empty_doctors():
    assert search_doctor_by_name({}, "Alice") == {}


def test_empty_keyword_returns_all():
    doctors = {
        "D1": {"name": "Dr. Alice"},
        "D2": {"name": "Dr. Bob"},
    }
    assert search_doctor_by_name(doctors, "") == doctors


def test_invalid_keyword_none_raises():
    doctors = {"D1": {"name": "Dr. Alice"}}
    with pytest.raises(AttributeError):
        search_doctor_by_name(doctors, None)


def test_invalid_doctors_none_raises():
    with pytest.raises(AttributeError):
        search_doctor_by_name(None, "Alice")


def test_missing_name_key_raises():
    doctors = {"D1": {"specialization": "Cardiology"}}
    with pytest.raises(KeyError):
        search_doctor_by_name(doctors, "Alice")
