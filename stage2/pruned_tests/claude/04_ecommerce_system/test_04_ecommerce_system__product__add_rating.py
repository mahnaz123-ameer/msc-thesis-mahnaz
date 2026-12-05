import pytest
from product import add_rating


def make():
    return {"p1": {"ratings": []}}


def test_add_valid_rating():
    products = make()
    assert add_rating(products, "p1", 4, "Good") == (True, "Rating added")
    assert products["p1"]["ratings"] == [4]


@pytest.mark.parametrize("rating", [1, 5, 3, 2.5])
def test_boundaries_and_middle_accepted(rating):
    products = make()
    assert add_rating(products, "p1", rating)[0] is True
    assert products["p1"]["ratings"] == [rating]


def test_multiple_ratings_appended():
    products = make()
    add_rating(products, "p1", 5)
    add_rating(products, "p1", 3)
    assert products["p1"]["ratings"] == [5, 3]


def test_review_not_stored():
    products = make()
    add_rating(products, "p1", 5, "Great")
    assert products["p1"] == {"ratings": [5]}


def test_product_not_found():
    assert add_rating({}, "p1", 5) == (False, "Product not found")


@pytest.mark.parametrize("rating", [0, 0.99, 5.01, 6, -1])
def test_out_of_range_rejected(rating):
    products = make()
    assert add_rating(products, "p1", rating) == (False, "Rating must be 1-5")
    assert products["p1"]["ratings"] == []


def test_non_numeric_rating_raises():
    with pytest.raises(TypeError):
        add_rating(make(), "p1", "5")


def test_missing_ratings_list_raises():
    with pytest.raises(KeyError):
        add_rating({"p1": {}}, "p1", 5)
