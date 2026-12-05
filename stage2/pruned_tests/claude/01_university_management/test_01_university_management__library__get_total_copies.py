import pytest
from library import get_total_copies


def test_sum_of_copies():
    catalog = {
        "B1": {"copies": 5, "borrowed": 2},
        "B2": {"copies": 3, "borrowed": 3},
        "B3": {"copies": 4, "borrowed": 0},
    }
    assert get_total_copies(catalog) == 12


def test_single_book():
    assert get_total_copies({"B1": {"copies": 7, "borrowed": 0}}) == 7


def test_includes_borrowed_copies():
    catalog = {"B1": {"copies": 3, "borrowed": 3}}
    assert get_total_copies(catalog) == 3


def test_zero_copies():
    catalog = {"B1": {"copies": 0, "borrowed": 0}, "B2": {"copies": 0, "borrowed": 0}}
    assert get_total_copies(catalog) == 0


def test_empty_catalog_returns_zero():
    assert get_total_copies({}) == 0


def test_does_not_modify_catalog():
    catalog = {"B1": {"copies": 5, "borrowed": 2}}
    get_total_copies(catalog)
    assert catalog == {"B1": {"copies": 5, "borrowed": 2}}


def test_missing_copies_key_raises():
    with pytest.raises(KeyError):
        get_total_copies({"B1": {"borrowed": 1}})


def test_non_numeric_copies_raises():
    with pytest.raises(TypeError):
        get_total_copies({"B1": {"copies": "5", "borrowed": 0}})


def test_none_catalog_raises():
    with pytest.raises(AttributeError):
        get_total_copies(None)
