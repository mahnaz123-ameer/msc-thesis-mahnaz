import pytest
from product import get_average_rating


def test_average():
    products = {"p1": {"ratings": [5, 4, 3]}}
    assert get_average_rating(products, "p1") == 4.0


def test_rounded_average():
    products = {"p1": {"ratings": [5, 4, 4]}}
    assert get_average_rating(products, "p1") == 4.33


def test_single_rating():
    assert get_average_rating({"p1": {"ratings": [2]}}, "p1") == 2.0


def test_no_ratings_returns_zero_float():
    result = get_average_rating({"p1": {"ratings": []}}, "p1")
    assert result == 0.0
    assert isinstance(result, float)


def test_product_not_found_returns_none():
    assert get_average_rating({}, "p1") is None


def test_does_not_modify_ratings():
    products = {"p1": {"ratings": [1, 5]}}
    get_average_rating(products, "p1")
    assert products["p1"]["ratings"] == [1, 5]


def test_missing_ratings_key_raises():
    with pytest.raises(KeyError):
        get_average_rating({"p1": {}}, "p1")


def test_non_numeric_ratings_raise():
    with pytest.raises(TypeError):
        get_average_rating({"p1": {"ratings": ["5", "4"]}}, "p1")
