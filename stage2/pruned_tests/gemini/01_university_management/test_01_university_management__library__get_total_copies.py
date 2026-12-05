import pytest
from library import get_total_copies

def test_get_total_copies_normal():
    catalog = {
        "Book A": {"copies": 5},
        "Book B": {"copies": 3},
        "Book C": {"copies": 10},
    }
    assert get_total_copies(catalog) == 18

def test_get_total_copies_empty_catalog():
    catalog = {}
    assert get_total_copies(catalog) == 0

def test_get_total_copies_single_book():
    catalog = {
        "Only Book": {"copies": 1}
    }
    assert get_total_copies(catalog) == 1

def test_get_total_copies_zero_copies():
    catalog = {
        "Book A": {"copies": 0},
        "Book B": {"copies": 0}
    }
    assert get_total_copies(catalog) == 0

def test_get_total_copies_invalid_structure():
    catalog = {
        "Book A": {"wrong_key": 5}
    }
    with pytest.raises(KeyError):
        get_total_copies(catalog)
