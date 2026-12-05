import pytest
from doctor import search_doctor_by_name


def make_doctors():
    return {
        "D1": {"name": "Dr. John Smith"},
        "D2": {"name": "Dr. Jane Smithson"},
        "D3": {"name": "Dr. Ahmed Khan"},
    }


def test_partial_match_multiple():
    assert set(search_doctor_by_name(make_doctors(), "Smith")) == {"D1", "D2"}


def test_case_insensitive():
    assert set(search_doctor_by_name(make_doctors(), "kHaN")) == {"D3"}


def test_full_name_match():
    assert set(search_doctor_by_name(make_doctors(), "Dr. John Smith")) == {"D1"}


def test_no_match_returns_empty():
    assert search_doctor_by_name(make_doctors(), "Brown") == {}


def test_empty_keyword_matches_all():
    assert set(search_doctor_by_name(make_doctors(), "")) == {"D1", "D2", "D3"}


def test_common_prefix_matches_all():
    assert len(search_doctor_by_name(make_doctors(), "dr.")) == 3


def test_empty_doctors():
    assert search_doctor_by_name({}, "Smith") == {}


def test_values_are_same_objects():
    doctors = make_doctors()
    assert search_doctor_by_name(doctors, "Ahmed")["D3"] is doctors["D3"]


def test_inactive_doctors_also_returned():
    doctors = {"D1": {"name": "Dr. X", "active": False}}
    assert "D1" in search_doctor_by_name(doctors, "x")


def test_whitespace_keyword():
    assert set(search_doctor_by_name(make_doctors(), "Jane ")) == {"D2"}


def test_none_keyword_raises():
    with pytest.raises(AttributeError):
        search_doctor_by_name(make_doctors(), None)


def test_missing_name_key_raises():
    with pytest.raises(KeyError):
        search_doctor_by_name({"D1": {"specialization": "X"}}, "a")


def test_none_doctors_raises():
    with pytest.raises(AttributeError):
        search_doctor_by_name(None, "Smith")
