import pytest
from doctor import get_doctors_by_specialization


def test_matching_active_doctors():
    doctors = {
        "D1": {"name": "Dr. Alice", "specialization": "Cardiology", "active": True},
        "D2": {"name": "Dr. Bob", "specialization": "Neurology", "active": True},
        "D3": {"name": "Dr. Carol", "specialization": "Cardiology", "active": False},
    }
    result = get_doctors_by_specialization(doctors, "Cardiology")
    assert result == {
        "D1": {"name": "Dr. Alice", "specialization": "Cardiology", "active": True},
    }


def test_case_insensitive_matching():
    doctors = {
        "D1": {"name": "Dr. Alice", "specialization": "Cardiology", "active": True},
        "D2": {"name": "Dr. Bob", "specialization": "CARDIOLOGY", "active": True},
    }
    result = get_doctors_by_specialization(doctors, "cardiology")
    assert set(result.keys()) == {"D1", "D2"}


def test_no_matching_specialization():
    doctors = {
        "D1": {"name": "Dr. Alice", "specialization": "Cardiology", "active": True},
    }
    assert get_doctors_by_specialization(doctors, "Dermatology") == {}


def test_all_matching_inactive():
    doctors = {
        "D1": {"name": "Dr. Alice", "specialization": "Cardiology", "active": False},
    }
    assert get_doctors_by_specialization(doctors, "Cardiology") == {}


def test_empty_doctors():
    assert get_doctors_by_specialization({}, "Cardiology") == {}


def test_empty_specialization_string():
    doctors = {
        "D1": {"name": "Dr. Alice", "specialization": "", "active": True},
        "D2": {"name": "Dr. Bob", "specialization": "Cardiology", "active": True},
    }
    assert get_doctors_by_specialization(doctors, "") == {
        "D1": {"name": "Dr. Alice", "specialization": "", "active": True},
    }


def test_invalid_doctors_none_raises():
    with pytest.raises(AttributeError):
        get_doctors_by_specialization(None, "Cardiology")


def test_invalid_specialization_none_raises():
    doctors = {
        "D1": {"name": "Dr. Alice", "specialization": "Cardiology", "active": True},
    }
    with pytest.raises(AttributeError):
        get_doctors_by_specialization(doctors, None)


def test_missing_specialization_key_raises():
    doctors = {"D1": {"name": "Dr. Alice", "active": True}}
    with pytest.raises(KeyError):
        get_doctors_by_specialization(doctors, "Cardiology")
