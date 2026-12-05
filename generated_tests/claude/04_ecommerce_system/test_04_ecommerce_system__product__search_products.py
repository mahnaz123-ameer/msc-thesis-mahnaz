import pytest
from product import search_products


@pytest.fixture
def products():
    return {
        "p1": {"name": "Samsung Galaxy Phone", "active": True},
        "p2": {"name": "iPhone Case", "active": True},
        "p3": {"name": "Old Phone", "active": False},
        "p4": {"name": "Laptop", "active": True},
    }


def test_keyword_match_case_insensitive(products):
    assert set(search_products(products, "phone")) == {"p1", "p2"}


def test_uppercase_keyword(products):
    assert set(search_products(products, "PHONE")) == {"p1", "p2"}


def test_inactive_excluded(products):
    assert "p3" not in search_products(products, "old")


def test_substring_match(products):
    assert set(search_products(products, "lap")) == {"p4"}


def test_no_match(products):
    assert search_products(products, "tablet") == {}


def test_empty_keyword_matches_all_active(products):
    assert set(search_products(products, "")) == {"p1", "p2", "p4"}


def test_empty_products():
    assert search_products({}, "phone") == {}


def test_none_keyword_raises(products):
    with pytest.raises(AttributeError):
        search_products(products, None)


def test_missing_name_raises():
    with pytest.raises(KeyError):
        search_products({"p1": {"active": True}}, "x")
