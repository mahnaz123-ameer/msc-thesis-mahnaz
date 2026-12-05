import pytest
from product import calculate_seller_revenue


@pytest.fixture
def products():
    return {
        "p1": {"seller_id": "s1", "price": 100, "sold_count": 3},
        "p2": {"seller_id": "s1", "price": 49.99, "sold_count": 2},
        "p3": {"seller_id": "s2", "price": 500, "sold_count": 10},
    }


def test_revenue_for_seller(products):
    assert calculate_seller_revenue(products, "s1") == 399.98


def test_other_seller(products):
    assert calculate_seller_revenue(products, "s2") == 5000


def test_unknown_seller_zero(products):
    assert calculate_seller_revenue(products, "s9") == 0


def test_empty_products():
    assert calculate_seller_revenue({}, "s1") == 0


def test_zero_sold_count():
    products = {"p1": {"seller_id": "s1", "price": 100, "sold_count": 0}}
    assert calculate_seller_revenue(products, "s1") == 0


def test_rounding():
    products = {"p1": {"seller_id": "s1", "price": 0.1, "sold_count": 3}}
    assert calculate_seller_revenue(products, "s1") == 0.3


def test_missing_seller_id_raises():
    with pytest.raises(KeyError):
        calculate_seller_revenue({"p1": {"price": 1, "sold_count": 1}}, "s1")


def test_missing_sold_count_for_seller_raises():
    with pytest.raises(KeyError):
        calculate_seller_revenue({"p1": {"seller_id": "s1", "price": 1}}, "s1")
