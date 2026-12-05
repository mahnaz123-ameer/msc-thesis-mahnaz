import pytest
from patient import search_by_name


def _patients():
    return {
        "P1": {"name": "Alice Smith"},
        "P2": {"name": "Bob Jones"},
        "P3": {"name": "alice cooper"},
        "P4": {"name": "Malice"},
    }


def test_exact_name():
    assert set(search_by_name(_patients(), "Bob Jones")) == {"P2"}


def test_partial_match():
    assert set(search_by_name(_patients(), "Jon")) == {"P2"}


def test_case_insensitive():
    assert set(search_by_name(_patients(), "ALICE")) == {"P1", "P3", "P4"}


def test_substring_in_middle():
    assert set(search_by_name(_patients(), "lic")) == {"P1", "P3", "P4"}


def test_no_match():
    assert search_by_name(_patients(), "Zed") == {}


def test_empty_query_matches_all():
    assert set(search_by_name(_patients(), "")) == {"P1", "P2", "P3", "P4"}


def test_empty_patients():
    assert search_by_name({}, "alice") == {}


def test_whitespace_query():
    assert set(search_by_name(_patients(), " ")) == {"P1", "P2", "P3"}


def test_returns_same_info_objects():
    patients = _patients()
    assert search_by_name(patients, "bob")["P2"] is patients["P2"]


def test_does_not_mutate_names():
    patients = _patients()
    search_by_name(patients, "alice")
    assert patients["P1"]["name"] == "Alice Smith"


def test_none_query_raises():
    with pytest.raises(AttributeError):
        search_by_name(_patients(), None)


def test_int_query_raises():
    with pytest.raises(AttributeError):
        search_by_name(_patients(), 123)


def test_missing_name_key_raises():
    with pytest.raises(KeyError):
        search_by_name({"P1": {"age": 3}}, "a")


def test_none_patients_raises():
    with pytest.raises(AttributeError):
        search_by_name(None, "a")
