import pytest
from library import get_available_copies

def test_get_available_copies_normal():
    catalog = {
        "123": {"copies": 5, "borrowed": 2},
        "456": {"copies": 10, "borrowed": 0}
    }
    assert get_available_copies(catalog, "123") == 3
    assert get_available_copies(catalog, "456") == 10

def test_get_available_copies_all_borrowed():
    catalog = {
        "789": {"copies": 3, "borrowed": 3}
    }
    assert get_available_copies(catalog, "789") == 0

def test_get_available_copies_none_borrowed():
    catalog = {
        "111": {"copies": 4, "borrowed": 0}
    }
    assert get_available_copies(catalog, "111") == 4

def test_get_available_copies_book_not_in_catalog():
    catalog = {
        "123": {"copies": 5, "borrowed": 2}
    }
    assert get_available_copies(catalog, "999") == 0

def test_get_available_copies_empty_catalog():
    catalog = {}
    assert get_available_copies(catalog, "123") == 0
