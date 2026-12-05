import pytest
from library import get_total_borrowed


def test_sum_of_borrowed():
    catalog = {
        "B1": {"copies": 5, "borrowed": 2},
        "B2": {"copies": 3, "borrowed": 3},
        "B3": {"copies": 4, "borrowed": 0},
    }
    assert get_total_borrowed(catalog) == 5


def test_single_book():
    assert get_total_borrowed({"B1": {"copies": 5, "borrowed": 4}}) == 4


def test_nothing_borrowed():
    catalog = {"B1": {"copies": 5, "borrowed": 0}, "B2": {"copies": 1, "borrowed": 0}}
    assert get_total_borrowed(catalog) == 0


def test_empty_catalog_returns_zero():
    assert get_total_borrowed({}) == 0


def test_large_values():
    catalog = {f"B{i}": {"copies": 1000, "borrowed": 1000} for i in range(100)}
    assert get_total_borrowed(catalog) == 100000


def test_does_not_modify_catalog():
    catalog = {"B1": {"copies": 5, "borrowed": 2}}
    get_total_borrowed(catalog)
    assert catalog == {"B1": {"copies": 5, "borrowed": 2}}


def test_missing_borrowed_key_raises():
    with pytest.raises(KeyError):
        get_total_borrowed({"B1": {"copies": 5}})


def test_non_numeric_borrowed_raises():
    with pytest.raises(TypeError):
        get_total_borrowed({"B1": {"copies": 5, "borrowed": "2"}})


def test_none_catalog_raises():
    with pytest.raises(AttributeError):
        get_total_borrowed(None)
