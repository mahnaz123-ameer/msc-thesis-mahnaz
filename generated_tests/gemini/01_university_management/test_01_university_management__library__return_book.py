import pytest
from library import return_book


def test_return_book_success():
    catalog = {"b1": {"borrowed": 1}}
    borrowed = {"s1": [{"book_id": "b1"}]}
    
    success, message = return_book(catalog, borrowed, "b1", "s1")
    
    assert success is True
    assert message == "Book returned"
    assert catalog["b1"]["borrowed"] == 0
    assert borrowed["s1"] == []


def test_return_book_not_in_catalog():
    catalog = {}
    borrowed = {"s1": [{"book_id": "b1"}]}
    
    success, message = return_book(catalog, borrowed, "b1", "s1")
    
    assert success is False
    assert message == "Book not found"


def test_return_book_student_has_no_borrows():
    catalog = {"b1": {"borrowed": 1}}
    borrowed = {}
    
    success, message = return_book(catalog, borrowed, "b1", "s1")
    
    assert success is False
    assert message == "No borrow record found"


def test_return_book_student_has_not_borrowed_this_specific_book():
    catalog = {"b1": {"borrowed": 1}, "b2": {"borrowed": 0}}
    borrowed = {"s1": [{"book_id": "b2"}]}
    
    success, message = return_book(catalog, borrowed, "b1", "s1")
    
    assert success is False
    assert message == "Student has not borrowed this book"
    # Ensure catalog and borrowed structures remain unchanged
    assert catalog["b1"]["borrowed"] == 1
    assert borrowed["s1"] == [{"book_id": "b2"}]


def test_return_book_multiple_books_borrowed_by_same_student():
    catalog = {
        "b1": {"borrowed": 1},
        "b2": {"borrowed": 1}
    }
    borrowed = {
        "s1": [
            {"book_id": "b1"},
            {"book_id": "b2"}
        ]
    }
    
    success, message = return_book(catalog, borrowed, "b1", "s1")
    
    assert success is True
    assert message == "Book returned"
    assert catalog["b1"]["borrowed"] == 0
    assert catalog["b2"]["borrowed"] == 1
    assert borrowed["s1"] == [{"book_id": "b2"}]
