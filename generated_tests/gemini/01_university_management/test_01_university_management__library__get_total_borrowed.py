import pytest
from library import get_total_borrowed


def test_get_total_borrowed_normal():
    catalog = {
        "book1": {"borrowed": 2, "total": 5},
        "book2": {"borrowed": 0, "total": 3},
        "book3": {"borrowed": 4, "total": 4},
    }
    assert get_total_borrowed(catalog) == 6


def test_get_total_borrowed_empty_catalog():
    catalog = {}
    assert get_total_borrowed(catalog) == 0


def test_get_total_borrowed_all_zero():
    catalog = {
        "book1": {"borrowed": 0, "total": 5},
        "book2": {"borrowed": 0, "total": 2},
    }
    assert get_total_borrowed(catalog) == 0


def test_get_total_borrowed_single_book():
    catalog = {
        "book1": {"borrowed": 3, "total": 3}
    }
    assert get_total_borrowed(catalog) == 3


def test_get_total_borrowed_invalid_input_type():
    with pytest.raises(TypeError):
        get_total_borrowed(None)


def test_get_total_borrowed_missing_key():
    catalog = {
        "book1": {"total": 5},  # missing "borrowed" key
    }
    with pytest.raises(KeyError):
        get_total_borrowed(catalog)
