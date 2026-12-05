import pytest
from product import add_rating


def test_add_rating_valid():
    products = {"p1": {"name": "Laptop", "ratings": []}}
    success, message = add_rating(products, "p1", 4)
    assert success is True
    assert message == "Rating added"
    assert products["p1"]["ratings"] == [4]


def test_add_rating_with_review_argument():
    products = {"p1": {"name": "Laptop", "ratings": []}}
    success, message = add_rating(products, "p1", 5, review="Excellent quality!")
    assert success is True
    assert message == "Rating added"
    assert products["p1"]["ratings"] == [5]


def test_add_rating_multiple_ratings_same_product():
    products = {"p1": {"name": "Phone", "ratings": [5]}}
    assert add_rating(products, "p1", 3) == (True, "Rating added")
    assert add_rating(products, "p1", 4) == (True, "Rating added")
    assert products["p1"]["ratings"] == [5, 3, 4]


def test_add_rating_does_not_modify_other_products():
    products = {
        "p1": {"name": "Phone", "ratings": [4]},
        "p2": {"name": "Tablet", "ratings": [2]},
    }
    success, message = add_rating(products, "p1", 5)
    assert (success, message) == (True, "Rating added")
    assert products["p1"]["ratings"] == [4, 5]
    assert products["p2"]["ratings"] == [2]


def test_add_rating_lower_boundary():
    products = {"p1": {"ratings": []}}
    success, message = add_rating(products, "p1", 1)
    assert (success, message) == (True, "Rating added")
    assert products["p1"]["ratings"] == [1]


def test_add_rating_upper_boundary():
    products = {"p1": {"ratings": []}}
    success, message = add_rating(products, "p1", 5)
    assert (success, message) == (True, "Rating added")
    assert products["p1"]["ratings"] == [5]


def test_add_rating_float_within_range():
    products = {"p1": {"ratings": []}}
    success, message = add_rating(products, "p1", 4.5)
    assert (success, message) == (True, "Rating added")
    assert products["p1"]["ratings"] == [4.5]


def test_add_rating_below_minimum():
    products = {"p1": {"ratings": [3]}}
    success, message = add_rating(products, "p1", 0)
    assert (success, message) == (False, "Rating must be 1-5")
    assert products["p1"]["ratings"] == [3]


def test_add_rating_negative():
    products = {"p1": {"ratings": []}}
    success, message = add_rating(products, "p1", -2)
    assert (success, message) == (False, "Rating must be 1-5")
    assert products["p1"]["ratings"] == []


def test_add_rating_just_below_minimum_float():
    products = {"p1": {"ratings": []}}
    success, message = add_rating(products, "p1", 0.99)
    assert (success, message) == (False, "Rating must be 1-5")
    assert products["p1"]["ratings"] == []


def test_add_rating_above_maximum():
    products = {"p1": {"ratings": [4]}}
    success, message = add_rating(products, "p1", 6)
    assert (success, message) == (False, "Rating must be 1-5")
    assert products["p1"]["ratings"] == [4]


def test_add_rating_just_above_maximum_float():
    products = {"p1": {"ratings": []}}
    success, message = add_rating(products, "p1", 5.01)
    assert (success, message) == (False, "Rating must be 1-5")
    assert products["p1"]["ratings"] == []


def test_add_rating_product_not_found():
    products = {"p1": {"ratings": [5]}}
    success, message = add_rating(products, "p999", 4)
    assert (success, message) == (False, "Product not found")
    assert products["p1"]["ratings"] == [5]


def test_add_rating_empty_products_dict():
    products = {}
    success, message = add_rating(products, "p1", 3)
    assert (success, message) == (False, "Product not found")
    assert products == {}


def test_add_rating_missing_product_and_invalid_rating_prefers_not_found():
    products = {"p1": {"ratings": []}}
    success, message = add_rating(products, "unknown", 10)
    assert (success, message) == (False, "Product not found")


def test_add_rating_non_numeric_rating_raises_type_error():
    products = {"p1": {"ratings": []}}
    with pytest.raises(TypeError):
        add_rating(products, "p1", "5")


def test_add_rating_none_rating_raises_type_error():
    products = {"p1": {"ratings": []}}
    with pytest.raises(TypeError):
        add_rating(products, "p1", None)


def test_add_rating_missing_ratings_key_raises_key_error():
    products = {"p1": {"name": "Laptop"}}
    with pytest.raises(KeyError):
        add_rating(products, "p1", 4)


def test_add_rating_non_list_ratings_raises_attribute_error():
    products = {"p1": {"ratings": None}}
    with pytest.raises(AttributeError):
        add_rating(products, "p1", 4)


def test_add_rating_unhashable_product_id_raises_type_error():
    products = {"p1": {"ratings": []}}
    with pytest.raises(TypeError):
        add_rating(products, ["p1"], 4)
