import pytest
from library import remove_book


@pytest.fixture
def catalog():
    return {
        "B1": {"title": "Dune", "copies": 2, "borrowed": 0},
        "B2": {"title": "SICP", "copies": 3, "borrowed": 1},
    }


def test_remove_book_success(catalog):
    assert remove_book(catalog, "B1") == (True, "Book removed")
    assert "B1" not in catalog
    assert "B2" in catalog


def test_book_not_found(catalog):
    assert remove_book(catalog, "B9") == (False, "Book not found")
    assert len(catalog) == 2


def test_cannot_remove_borrowed_book(catalog):
    assert remove_book(catalog, "B2") == (False, "Cannot remove book with active borrows")
    assert "B2" in catalog


def test_remove_twice(catalog):
    remove_book(catalog, "B1")
    assert remove_book(catalog, "B1") == (False, "Book not found")


def test_remove_from_empty_catalog():
    assert remove_book({}, "B1") == (False, "Book not found")


def test_remove_after_all_returned(catalog):
    catalog["B2"]["borrowed"] = 0
    assert remove_book(catalog, "B2") == (True, "Book removed")
    assert catalog == {"B1": {"title": "Dune", "copies": 2, "borrowed": 0}}


def test_negative_borrowed_allows_removal():
    catalog = {"B1": {"borrowed": -1}}
    assert remove_book(catalog, "B1") == (True, "Book removed")


def test_none_book_id_not_found(catalog):
    assert remove_book(catalog, None) == (False, "Book not found")


def test_missing_borrowed_key_raises_keyerror():
    with pytest.raises(KeyError):
        remove_book({"B1": {"title": "X"}}, "B1")


def test_none_catalog_raises_type_error():
    with pytest.raises(TypeError):
        remove_book(None, "B1")


def test_unhashable_book_id_raises_type_error(catalog):
    with pytest.raises(TypeError):
        remove_book(catalog, ["B1"])
