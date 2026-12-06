import pytest
from library import add_copies


def test_add_copies_success():
    catalog = {
        "123": {"title": "Python Programming", "copies": 5}
    }
    success, message = add_copies(catalog, "123", 3)
    assert success is True
    assert message == "3 copies added"
    assert catalog["123"]["copies"] == 8


def test_add_copies_book_not_found():
    catalog = {
        "123": {"title": "Python Programming", "copies": 5}
    }
    success, message = add_copies(catalog, "999", 2)
    assert success is False
    assert message == "Book not found"
    assert catalog["123"]["copies"] == 5


def test_add_copies_zero_copies():
    catalog = {
        "123": {"title": "Python Programming", "copies": 5}
    }
    success, message = add_copies(catalog, "123", 0)
    assert success is False
    assert message == "Must add at least 1 copy"
    assert catalog["123"]["copies"] == 5


def test_add_copies_negative_copies():
    catalog = {
        "123": {"title": "Python Programming", "copies": 5}
    }
    success, message = add_copies(catalog, "123", -2)
    assert success is False
    assert message == "Must add at least 1 copy"
    assert catalog["123"]["copies"] == 5
