import pytest
from medicine import get_medicines_by_category


def _inv():
    return {
        "M1": {"name": "Paracetamol", "category": "Analgesic"},
        "M2": {"name": "Amoxicillin", "category": "Antibiotic"},
        "M3": {"name": "Ibuprofen", "category": "ANALGESIC"},
    }


def test_matching_category():
    assert set(get_medicines_by_category(_inv(), "Analgesic")) == {"M1", "M3"}


def test_case_insensitive_query():
    assert set(get_medicines_by_category(_inv(), "antibiotic")) == {"M2"}
    assert set(get_medicines_by_category(_inv(), "ANTIBIOTIC")) == {"M2"}


def test_no_match():
    assert get_medicines_by_category(_inv(), "Antiviral") == {}


def test_partial_category_not_matched():
    assert get_medicines_by_category(_inv(), "Anal") == {}


def test_whitespace_not_stripped():
    assert get_medicines_by_category(_inv(), " Analgesic ") == {}


def test_empty_category_string():
    assert get_medicines_by_category(_inv(), "") == {}


def test_empty_inventory():
    assert get_medicines_by_category({}, "Analgesic") == {}


def test_values_are_original():
    inv = _inv()
    assert get_medicines_by_category(inv, "analgesic")["M1"] is inv["M1"]


def test_none_category_raises():
    with pytest.raises(AttributeError):
        get_medicines_by_category(_inv(), None)


def test_missing_category_key_raises():
    with pytest.raises(KeyError):
        get_medicines_by_category({"M1": {"name": "X"}}, "Analgesic")
