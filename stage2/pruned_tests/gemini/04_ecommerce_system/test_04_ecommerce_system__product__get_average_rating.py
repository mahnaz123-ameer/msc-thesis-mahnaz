import pytest
from product import get_average_rating


def test_single_rating():
    products = {"p1": {"ratings": [5]}}
    assert get_average_rating(products, "p1") == 5.0


def test_multiple_integer_ratings_exact_average():
    products = {"p1": {"ratings": [3, 4, 5]}}
    assert get_average_rating(products, "p1") == 4.0


def test_multiple_ratings_rounded_to_two_decimals():
    products = {"p1": {"ratings": [4, 5, 5]}}
    assert get_average_rating(products, "p1") == 4.67


def test_float_ratings():
    products = {"p1": {"ratings": [4.25, 4.75, 4.1]}}
    assert get_average_rating(products, "p1") == 4.37


def test_selects_correct_product_among_multiple():
    products = {
        "p1": {"ratings": [1, 2]},
        "p2": {"ratings": [5, 5, 4]},
        "p3": {"ratings": []},
    }
    assert get_average_rating(products, "p2") == 4.67


def test_integer_and_tuple_product_ids():
    products = {
        101: {"ratings": [2, 4]},
        ("cat", 1): {"ratings": [3, 3, 4]},
    }
    assert get_average_rating(products, 101) == 3.0
    assert get_average_rating(products, ("cat", 1)) == 3.33


def test_product_not_found_returns_none():
    products = {"p1": {"ratings": [5]}}
    assert get_average_rating(products, "missing") is None


def test_empty_products_dict_returns_none():
    assert get_average_rating({}, "p1") is None


def test_empty_ratings_list_returns_zero_float():
    products = {"p1": {"ratings": []}}
    result = get_average_rating(products, "p1")
    assert result == 0.0
    assert isinstance(result, float)


def test_falsy_ratings_none_or_empty_tuple_returns_zero_float():
    products = {
        "p1": {"ratings": None},
        "p2": {"ratings": ()},
    }
    assert get_average_rating(products, "p1") == 0.0
    assert get_average_rating(products, "p2") == 0.0


def test_zero_ratings_list():
    products = {"p1": {"ratings": [0, 0, 0]}}
    assert get_average_rating(products, "p1") == 0.0


def test_negative_and_mixed_ratings():
    products = {"p1": {"ratings": [-2, 4, 5]}}
    assert get_average_rating(products, "p1") == 2.33


def test_none_as_product_id_absent_and_present():
    assert get_average_rating({"p1": {"ratings": [5]}}, None) is None
    assert get_average_rating({None: {"ratings": [4, 5]}}, None) == 4.5


def test_rounding_half_to_even_behavior():
    products = {
        "down": {"ratings": [1, 0, 0, 0, 0, 0, 0, 0]},  # 1/8 = 0.125 -> 0.12
        "up": {"ratings": [3, 0, 0, 0, 0, 0, 0, 0]},    # 3/8 = 0.375 -> 0.38
    }
    assert get_average_rating(products, "down") == 0.12
    assert get_average_rating(products, "up") == 0.38


def test_large_number_of_ratings():
    products = {"p1": {"ratings": [4] * 10000 + [5] * 10000}}
    assert get_average_rating(products, "p1") == 4.5


def test_missing_ratings_key_raises_key_error():
    products = {"p1": {"name": "Widget"}}
    with pytest.raises(KeyError):
        get_average_rating(products, "p1")


def test_products_none_raises_type_error():
    with pytest.raises(TypeError):
        get_average_rating(None, "p1")


def test_products_non_iterable_raises_type_error():
    with pytest.raises(TypeError):
        get_average_rating(123, "p1")


def test_unhashable_product_id_raises_type_error():
    products = {"p1": {"ratings": [5]}}
    with pytest.raises(TypeError):
        get_average_rating(products, ["p1"])


def test_product_entry_not_subscriptable_raises_type_error():
    products = {"p1": None}
    with pytest.raises(TypeError):
        get_average_rating(products, "p1")


def test_non_numeric_ratings_raises_type_error():
    products = {"p1": {"ratings": ["5", "4"]}}
    with pytest.raises(TypeError):
        get_average_rating(products, "p1")


def test_ratings_mixed_with_none_raises_type_error():
    products = {"p1": {"ratings": [4, None]}}
    with pytest.raises(TypeError):
        get_average_rating(products, "p1")


def test_non_iterable_truthy_ratings_raises_type_error():
    products = {"p1": {"ratings": 5}}
    with pytest.raises(TypeError):
        get_average_rating(products, "p1")
