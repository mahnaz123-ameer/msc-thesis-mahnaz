import pytest
from library import get_borrowed_books

def test_get_borrowed_books_normal_case():
    """Test retrieving books for a student who has borrowed multiple books."""
    borrowed = {
        "S101": ["Book A", "Book B"],
        "S102": ["Book C"]
    }
    assert get_borrowed_books(borrowed, "S101") == ["Book A", "Book B"]

def test_get_borrowed_books_single_book():
    """Test retrieving books for a student who has borrowed exactly one book."""
    borrowed = {
        "S101": ["Book A"],
    }
    assert get_borrowed_books(borrowed, "S101") == ["Book A"]

def test_get_borrowed_books_student_not_found():
    """Test retrieving books for a student ID that does not exist in the dictionary."""
    borrowed = {
        "S101": ["Book A"]
    }
    assert get_borrowed_books(borrowed, "S999") == []

def test_get_borrowed_books_empty_dictionary():
    """Test retrieving books when the borrowed dictionary is empty."""
    borrowed = {}
    assert get_borrowed_books(borrowed, "S101") == []

def test_get_borrowed_books_empty_list():
    """Test when the student exists in the dictionary but their borrowed list is empty."""
    borrowed = {
        "S101": []
    }
    assert get_borrowed_books(borrowed, "S101") == []

def test_get_borrowed_books_none_student_id():
    """Test passing None as the student ID."""
    borrowed = {
        None: ["Book X"]
    }
    assert get_borrowed_books(borrowed, None) == ["Book X"]

def test_get_borrowed_books_integer_student_id():
    """Test using integer keys instead of strings."""
    borrowed = {
        101: ["Python Programming", "Data Structures"]
    }
    assert get_borrowed_books(borrowed, 101) == ["Python Programming", "Data Structures"]
