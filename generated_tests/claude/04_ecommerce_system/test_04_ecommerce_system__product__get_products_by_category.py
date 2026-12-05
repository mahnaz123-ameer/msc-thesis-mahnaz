import pytest
from product import get_products_by_category


@pytest.fixture
def products():
    return {
        "p1": {"category": "Electronics", "active": True},
        "p2": {"category": "electronics", "active": True},
        "p3": {"category": "Electronics", "active": False},
        "p4": {"category": "Books", "active": True},
    }


def test_matches_active_products_case_insensitive(products):
    assert set(get_products_by_category(products, "electronics")) == {"p1", "p2"}


def test_query_case_insensitive(products):
    assert set(get_products_by_category(products, "ELECTRONICS")) == {"p1", "p2"}


def test_single_category(products):
    assert get_products_by_category(products, "books") == {"p4": products["p4"]}


def test_inactive_excluded(products):
    assert "p3" not in get_products_by_category(products, "Electronics")


def test_unknown_category(products):
    assert get_products_by_category(products, "toys") == {}


def test_partial_match_not_allowed(products):
    assert get_products_by_category(products, "electro") == {}


def test_empty_products():
    assert get_products_by_category({}, "books") == {}


def test_none_category_raises(products):
    with pytest.raises(AttributeError):
        get_products_by_category(products, None)


def test_missing_category_key_raises():
    with pytest.raises(KeyError):
        get_products_by_category({"p1": {"active": True}}, "books")
