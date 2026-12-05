import pytest
from library import get_available_copies


@pytest.fixture
def catalog():
    return {
        "B1": {"title": "Algorithms", "copies": 5, "borrowed": 2},
        "B2": {"title": "Databases", "copies": 3, "borrowed": 3},
        "B3": {"title": "Networks", "copies": 4, "borrowed": 0},
        "B4": {"title": "Old Book", "copies": 0, "borrowed": 0},
    }


def test_some_copies_available(catalog):
    assert get_available_copies(catalog, "B1") == 3


def test_all_copies_borrowed(catalog):
    assert get_available_copies(catalog, "B2") == 0


def test_no_copies_borrowed(catalog):
    assert get_available_copies(catalog, "B3") == 4


def test_zero_copies_book(catalog):
    assert get_available_copies(catalog, "B4") == 0


def test_over_borrowed_returns_negative():
    catalog = {"B": {"copies": 1, "borrowed": 2}}
    assert get_available_copies(catalog, "B") == -1


def test_unknown_book_returns_zero(catalog):
    assert get_available_copies(catalog, "B999") == 0


def test_empty_catalog_returns_zero():
    assert get_available_copies({}, "B1") == 0


def test_none_book_id_returns_zero(catalog):
    assert get_available_copies(catalog, None) == 0


def test_missing_borrowed_key_raises():
    with pytest.raises(KeyError):
        get_available_copies({"B": {"copies": 3}}, "B")


def test_none_catalog_raises():
    with pytest.raises(TypeError):
        get_available_copies(None, "B1")
