import pytest
from seller import calculate_seller_performance_score


def test_calculate_seller_performance_score_perfect():
    sellers = {"sel1": {"rating": [5, 5], "total_sales": 1500}}
    assert calculate_seller_performance_score(sellers, "sel1") == 100.0




def test_calculate_seller_performance_score_no_ratings_zero_sales():
    sellers = {"sel1": {"rating": [], "total_sales": 0}}
    assert calculate_seller_performance_score(sellers, "sel1") == 0.0


def test_calculate_seller_performance_score_missing_seller():
    assert calculate_seller_performance_score({}, "missing") is None


def test_calculate_seller_performance_score_missing_key():
    with pytest.raises(KeyError):
        calculate_seller_performance_score({"sel1": {"rating": []}}, "sel1")
