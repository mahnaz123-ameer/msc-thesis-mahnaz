import pytest
from doctor import get_doctors_by_specialization


def make_doctors():
    return {
        "D1": {"name": "A", "specialization": "Cardiology", "active": True},
        "D2": {"name": "B", "specialization": "cardiology", "active": True},
        "D3": {"name": "C", "specialization": "Cardiology", "active": False},
        "D4": {"name": "D", "specialization": "Neurology", "active": True},
    }


def test_returns_active_doctors_for_specialization():
    assert set(get_doctors_by_specialization(make_doctors(), "Cardiology")) == {"D1", "D2"}


def test_case_insensitive_search():
    assert set(get_doctors_by_specialization(make_doctors(), "CARDIOLOGY")) == {"D1", "D2"}


def test_excludes_inactive_doctors():
    assert "D3" not in get_doctors_by_specialization(make_doctors(), "cardiology")


def test_single_match():
    assert set(get_doctors_by_specialization(make_doctors(), "neurology")) == {"D4"}


def test_no_match_returns_empty():
    assert get_doctors_by_specialization(make_doctors(), "Dermatology") == {}


def test_empty_doctors():
    assert get_doctors_by_specialization({}, "Cardiology") == {}


def test_partial_match_not_included():
    assert get_doctors_by_specialization(make_doctors(), "Cardio") == {}


def test_empty_specialization_string():
    assert get_doctors_by_specialization(make_doctors(), "") == {}


def test_values_are_same_objects():
    doctors = make_doctors()
    assert get_doctors_by_specialization(doctors, "Neurology")["D4"] is doctors["D4"]


def test_none_specialization_raises():
    with pytest.raises(AttributeError):
        get_doctors_by_specialization(make_doctors(), None)


def test_missing_specialization_key_raises():
    with pytest.raises(KeyError):
        get_doctors_by_specialization({"D1": {"active": True}}, "Cardiology")


def test_none_doctors_raises():
    with pytest.raises(AttributeError):
        get_doctors_by_specialization(None, "Cardiology")
