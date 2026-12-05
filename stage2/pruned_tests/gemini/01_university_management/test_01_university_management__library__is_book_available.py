import pytest
from library import is_book_available

def test_book_available_with_positive_copies(monkeypatch, catalog):
    # Mock get_available_copies to return a positive number
    monkeypatch.setattr("library.get_available_copies", lambda cat, bid: 3)
    assert is_book_available({}, "book_123") is True

def test_book_not_available_with_zero_copies(monkeypatch):
    # Mock get_available_copies to return 0
    monkeypatch.setattr("library.get_available_copies", lambda cat, bid: 0)
    assert is_book_available({}, "book_123") is False

def test_book_not_available_with_negative_copies(monkeypatch):
    # Mock get_available_copies to return a negative number (edge case)
    monkeypatch.setattr("library.get_available_copies", lambda cat, bid: -1)
    assert is_book_available({}, "book_123") is False

def test_book_available_with_single_copy(monkeypatch):
    # Mock get_available_copies to return exactly 1 copy (boundary case)
    monkeypatch.setattr("library.get_available_copies", lambda cat, bid: 1)
    assert is_book_available({}, "book_123") is True

def test_book_id_none(monkeypatch):
    # Test handling of None as book_id
    monkeypatch.setattr("library.get_available_copies", lambda cat, bid: 0)
    assert is_book_available({}, None) is False

def test_catalog_empty(monkeypatch):
    # Test handling of an empty catalog
    monkeypatch.setattr("library.get_available_copies", lambda cat, bid: 0)
    assert is_book_available({}, "non_existent") is False
