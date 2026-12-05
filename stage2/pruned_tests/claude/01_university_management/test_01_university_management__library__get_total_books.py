import pytest
from library import get_total_books


def test_multiple_titles():
    catalog = {
        "B1": {"copies": 5, "borrowed": 1},
        "B2": {"copies": 2, "borrowed": 0},
        "B3": {"copies": 1, "borrowed": 1},
    }
    assert get_total_books(catalog) == 3


def test_single_title():
    assert get_total_books({"B1": {"copies": 10, "borrowed": 0}}) == 1


def test_counts_titles_not_copies():
    catalog = {"B1": {"copies": 100, "borrowed": 0}}
    assert get_total_books(catalog) == 1


def test_title_with_zero_copies_still_counted():
    catalog = {"B1": {"copies": 0, "borrowed": 0}, "B2": {"copies": 1, "borrowed": 0}}
    assert get_total_books(catalog) == 2


def test_empty_catalog():
    assert get_total_books({}) == 0


def test_count_after_adding_title():
    catalog = {"B1": {"copies": 1, "borrowed": 0}}
    catalog["B2"] = {"copies": 1, "borrowed": 0}
    assert get_total_books(catalog) == 2


def test_none_catalog_raises():
    with pytest.raises(TypeError):
        get_total_books(None)


def test_integer_catalog_raises():
    with pytest.raises(TypeError):
        get_total_books(5)
