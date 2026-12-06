import pytest
from library import add_book


def test_add_book_normal():
    catalog = {}
    success, message = add_book(
        catalog, "B001", "Python 101", "Jane Doe", "1234567890", 5, "Programming"
    )
    
    assert success is True
    assert message == "Book added"
    assert catalog["B001"] == {
        "title": "Python 101",
        "author": "Jane Doe",
        "isbn": "1234567890",
        "copies": 5,
        "borrowed": 0,
        "category": "Programming",
    }


def test_add_book_default_arguments():
    catalog = {}
    success, message = add_book(
        catalog, "B002", "Default Book", "John Doe", "0987654321"
    )
    
    assert success is True
    assert message == "Book added"
    assert catalog["B002"] == {
        "title": "Default Book",
        "author": "John Doe",
        "isbn": "0987654321",
        "copies": 1,
        "borrowed": 0,
        "category": "General",
    }


def test_add_book_duplicate_id():
    catalog = {
        "B001": {
            "title": "Existing Book",
            "author": "Author",
            "isbn": "1111111111",
            "copies": 2,
            "borrowed": 0,
            "category": "Fiction",
        }
    }
    success, message = add_book(
        catalog, "B001", "New Book", "Another Author", "2222222222", 3
    )
    
    assert success is False
    assert message == "Book ID already exists"
    # Ensure catalog was not modified
    assert catalog["B001"]["title"] == "Existing Book"


def test_add_book_invalid_copies_zero():
    catalog = {}
    success, message = add_book(
        catalog, "B003", "Zero Copies", "Author", "3333333333", copies=0
    )
    
    assert success is False
    assert message == "Copies must be at least 1"
    assert "B003" not in catalog


def test_add_book_invalid_copies_negative():
    catalog = {}
    success, message = add_book(
        catalog, "B004", "Negative Copies", "Author", "4444444444", copies=-5
    )
    
    assert success is False
    assert message == "Copies must be at least 1"
    assert "B004" not in catalog
