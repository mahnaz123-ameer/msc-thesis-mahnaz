import pytest
from library import remove_book

def test_remove_book_success():
    """Test successfully removing a book that is not borrowed."""
    catalog = {
        "b1": {"title": "Python 101", "borrowed": 0}
    }
    success, message = remove_book(catalog, "b1")
    
    assert success is True
    assert message == "Book removed"
    assert "b1" not in catalog

def test_remove_book_not_found():
    """Test trying to remove a book ID that does not exist in the catalog."""
    catalog = {
        "b1": {"title": "Python 101", "borrowed": 0}
    }
    success, message = remove_book(catalog, "b999")
    
    assert success is False
    assert message == "Book not found"
    assert "b1" in catalog

def test_remove_book_active_borrows():
    """Test trying to remove a book that currently has active borrows."""
    catalog = {
        "b1": {"title": "Python 101", "borrowed": 1}
    }
    success, message = remove_book(catalog, "b1")
    
    assert success is False
    assert message == "Cannot remove book with active borrows"
    assert "b1" in catalog
    assert catalog["b1"]["borrowed"] == 1

def test_remove_book_multiple_active_borrows():
    """Test trying to remove a book with multiple active borrows."""
    catalog = {
        "b2": {"title": "Advanced Algorithms", "borrowed": 3}
    }
    success, message = remove_book(catalog, "b2")
    
    assert success is False
    assert message == "Cannot remove book with active borrows"
    assert "b2" in catalog
