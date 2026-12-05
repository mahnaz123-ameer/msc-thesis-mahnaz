from library import search_by_author
import pytest

def test_search_by_author_exact_match():
    catalog = {
        "1": {"title": "Book A", "author": "John Doe"},
        "2": {"title": "Book B", "author": "Jane Smith"},
        "3": {"title": "Book C", "author": "John Doe"}
    }
    result = search_by_author(catalog, "John Doe")
    expected = {
        "1": {"title": "Book A", "author": "John Doe"},
        "3": {"title": "Book C", "author": "John Doe"}
    }
    assert result == expected

def test_search_by_author_case_insensitive():
    catalog = {
        "1": {"title": "Book A", "author": "JOHNNY APPLESEED"},
        "2": {"title": "Book B", "author": "Jane Smith"}
    }
    # Search with different casing
    result = search_by_author(catalog, "johnny appleseed")
    expected = {
        "1": {"title": "Book A", "author": "JOHNNY APPLESEED"}
    }
    assert result == expected

    result_upper = search_by_author(catalog, "JOHNNY")
    assert result_upper == expected

def test_search_by_author_partial_match():
    catalog = {
        "1": {"title": "Book A", "author": "J.K. Rowling"},
        "2": {"title": "Book B", "author": "George R.R. Martin"},
        "3": {"title": "Book C", "author": "J. R. R. Tolkien"}
    }
    # Searching for "rowling" should match "J.K. Rowling"
    result = search_by_author(catalog, "rowling")
    assert result == {"1": {"title": "Book A", "author": "J.K. Rowling"}}

def test_search_by_author_no_match():
    catalog = {
        "1": {"title": "Book A", "author": "Alice"},
        "2": {"title": "Book B", "author": "Bob"}
    }
    result = search_by_author(catalog, "Charlie")
    assert result == {}

def test_search_by_author_empty_catalog():
    catalog = {}
    result = search_by_author(catalog, "Alice")
    assert result == {}

def test_search_by_author_empty_query():
    catalog = {
        "1": {"title": "Book A", "author": "Alice"},
        "2": {"title": "Book B", "author": "Bob"}
    }
    # An empty string is a substring of every string, so it should match all
    result = search_by_author(catalog, "")
    assert result == catalog
