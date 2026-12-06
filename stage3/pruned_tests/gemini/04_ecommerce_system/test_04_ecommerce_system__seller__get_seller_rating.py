import pytest
from seller import get_seller_rating


def test_get_seller_rating_normal():
    sellers = {"sel1": {"rating": [4, 5, 4]}}
    assert get_seller_rating(sellers, "sel1") == 4.33


def test_get_seller_rating_empty_list():
    sellers = {"sel1": {"rating": []}}
    assert get_seller_rating(sellers, "sel1") == 0.0


def test_get_seller_rating_missing_seller():
    assert get_seller_rating({}, "missing") is None


def test_get_seller_rating_single_rating():
    sellers = {"sel1": {"rating": [3]}}
    assert get_seller_rating(sellers, "sel1") == 3.0


def test_get_seller_rating_invalid_rating_elements():
    with pytest.raises(TypeError):
        get_seller_rating({"sel1": {"rating": ["5"]}}, "sel1")
