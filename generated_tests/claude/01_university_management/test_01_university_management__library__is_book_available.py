import pytest
from library import is_book_available


@pytest.fixture
def catalog():
    return {
        "B1": {"title": "Algorithms", "copies": 5, "borrowed": 2},
        "B2": {"title": "Databases", "copies": 3, "borrowed": 3},
        "B3": {"title": "Networks", "copies": 1, "borrowed": 0},
        "B4": {"title": "Old Book", "copies": 0, "borrowed": 0},
    }


def test_available_when_copies_left(catalog):
    assert is_book_available(catalog, "B1") is True


def test_not_available_when_all_borrowed(catalog):
    assert is_book_available(catalog, "B2") is False


def test_single_copy_available(catalog):
    assert is_book_available(catalog, "B3") is True


def test_zero_copies_not_available(catalog):
    assert is_book_available(catalog, "B4") is False


def test_over_borrowed_not_available():
    catalog = {"B": {"copies": 1, "borrowed": 2}}
    assert is_book_available(catalog, "B") is False


def test_unknown_book_not_available(catalog):
    assert is_book_available(catalog, "B999") is False


def test_empty_catalog_not_available():
    assert is_book_available({}, "B1") is False


def test_availability_changes_after_borrow(catalog):
    catalog["B3"]["borrowed"] = 1
    assert is_book_available(catalog, "B3") is False


def test_missing_copies_key_raises():
    with pytest.raises(KeyError):
        is_book_available({"B": {"borrowed": 0}}, "B")


def test_none_catalog_raises():
    with pytest.raises(TypeError):
        is_book_available(None, "B1")
