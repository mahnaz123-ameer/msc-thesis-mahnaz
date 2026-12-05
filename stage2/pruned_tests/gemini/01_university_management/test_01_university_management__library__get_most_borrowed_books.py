import pytest
from library import get_most_borrowed_books

def test_normal_case():
    catalog = {
        "Book A": {"borrowed": 10},
        "Book B": {"borrowed": 25},
        "Book C": {"borrowed": 5},
        "Book D": {"borrowed": 15},
    }
    result = get_most_borrowed_books(catalog, top_n=2)
    expected = [
        ("Book B", {"borrowed": 25}),
        ("Book D", {"borrowed": 15}),
    ]
    assert result == expected

def test_default_top_n():
    catalog = {
        f"Book {i}": {"borrowed": i} for i in range(10)
    }
    result = get_most_borrowed_books(catalog)
    # Default top_n is 5, should return 5 books with highest borrowed counts (9, 8, 7, 6, 5)
    assert len(result) == 5
    assert result[0] == ("Book 9", {"borrowed": 9})
    assert result[-1] == ("Book 5", {"borrowed": 5})

def test_top_n_larger_than_catalog():
    catalog = {
        "Book A": {"borrowed": 3},
        "Book B": {"borrowed": 7},
    }
    result = get_most_borrowed_books(catalog, top_n=10)
    assert len(result) == 2
    assert result[0] == ("Book B", {"borrowed": 7})
    assert result[1] == ("Book A", {"borrowed": 3})

def test_empty_catalog():
    catalog = {}
    result = get_most_borrowed_books(catalog, top_n=3)
    assert result == []

def test_top_n_zero():
    catalog = {
        "Book A": {"borrowed": 10},
        "Book B": {"borrowed": 20},
    }
    result = get_most_borrowed_books(catalog, top_n=0)
    assert result == []

def test_equal_borrow_counts():
    catalog = {
        "Book A": {"borrowed": 10},
        "Book B": {"borrowed": 10},
        "Book C": {"borrowed": 10},
    }
    result = get_most_borrowed_books(catalog, top_n=2)
    assert len(result) == 2
    # All have the same borrowed count, sorting stability/order will depend on dict iteration
    for item in result:
        assert item[1]["borrowed"] == 10
