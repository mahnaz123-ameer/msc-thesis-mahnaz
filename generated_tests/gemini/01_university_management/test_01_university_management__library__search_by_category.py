import pytest
from library import search_by_category


def test_search_by_category_normal():
    catalog = {
        "1": {"title": "Book A", "category": "Fiction"},
        "2": {"title": "Book B", "category": "Science"},
        "3": {"title": "Book C", "category": "fiction"},
    }
    result = search_by_category(catalog, "Fiction")
    expected = {
        "1": {"title": "Book A", "category": "Fiction"},
        "3": {"title": "Book C", "category": "fiction"},
    }
    assert result == expected


def test_search_by_category_case_insensitive():
    catalog = {
        "1": {"title": "Book A", "category": "COMPUTER SCIENCE"},
        "2": {"title": "Book B", "category": "History"},
    }
    result = search_by_category(catalog, "computer science")
    expected = {
        "1": {"title": "Book A", "category": "COMPUTER SCIENCE"}
    }
    assert result == expected


def test_search_by_category_no_match():
    catalog = {
        "1": {"title": "Book A", "category": "Fiction"},
        "2": {"title": "Book B", "category": "Science"},
    }
    result = search_by_category(catalog, "History")
    assert result == {}


def test_search_by_category_empty_catalog():
    catalog = {}
    result = search_by_category(catalog, "Fiction")
    assert result == {}


def test_search_by_category_empty_category():
    catalog = {
        "1": {"title": "Book A", "category": ""},
        "2": {"title": "Book B", "category": "Science"},
    }
    result = search_by_category(catalog, "")
    expected = {
        "1": {"title": "Book A", "category": ""}
    }
    assert result == expected
