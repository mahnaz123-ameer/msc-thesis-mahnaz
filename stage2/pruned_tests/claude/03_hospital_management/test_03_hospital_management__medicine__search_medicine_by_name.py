import pytest
from medicine import search_medicine_by_name


def _inv():
    return {
        "M1": {"name": "Paracetamol 500mg"},
        "M2": {"name": "Amoxicillin"},
        "M3": {"name": "Paracetamol Syrup"},
    }


def test_keyword_matches_multiple():
    assert set(search_medicine_by_name(_inv(), "paracetamol")) == {"M1", "M3"}


def test_case_insensitive():
    assert set(search_medicine_by_name(_inv(), "AMOX")) == {"M2"}


def test_partial_keyword():
    assert set(search_medicine_by_name(_inv(), "cillin")) == {"M2"}


def test_no_match():
    assert search_medicine_by_name(_inv(), "ibuprofen") == {}


def test_empty_keyword_matches_all():
    assert set(search_medicine_by_name(_inv(), "")) == {"M1", "M2", "M3"}


def test_keyword_with_space():
    assert set(search_medicine_by_name(_inv(), "ol s")) == {"M3"}


def test_empty_inventory():
    assert search_medicine_by_name({}, "para") == {}


def test_values_are_original():
    inv = _inv()
    assert search_medicine_by_name(inv, "amox")["M2"] is inv["M2"]


def test_none_keyword_raises():
    with pytest.raises(AttributeError):
        search_medicine_by_name(_inv(), None)


def test_missing_name_key_raises():
    with pytest.raises(KeyError):
        search_medicine_by_name({"M1": {}}, "x")
