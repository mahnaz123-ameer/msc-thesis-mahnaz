import pytest
from library import get_total_books


def test_get_total_books_normal():
    catalog = {
        "978-0132350884": {"title": "Clean Code", "author": "Robert C. Martin"},
        "978-0201633610": {"title": "Design Patterns", "author": "Erich Gamma"},
    }
    assert get_total_books(catalog) == 2


def test_get_total_books_empty():
    catalog = {}
    assert get_total_books(catalog) == 0


def test_get_total_books_single_item():
    catalog = {
        "978-0134494166": {"title": "The Pragmatic Programmer", "author": "David Thomas"}
    }
    assert get_total_books(catalog) == 1


def test_get_total_books_list_input():
    # If the catalog is represented as a list of book titles/objects
    catalog = ["Book A", "Book B", "Book C"]
    assert get_total_books(catalog) == 3


def test_get_total_books_invalid_input_none():
    with pytest.raises(TypeError):
        get_total_books(None)


def test_get_total_books_invalid_input_integer():
    with pytest.raises(TypeError):
        get_total_books(12345)
