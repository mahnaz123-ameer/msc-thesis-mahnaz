import pytest
from seller import add_seller_rating


def make():
    return {"s1": {"rating": []}}


def test_add_rating():
    sellers = make()
    assert add_seller_rating(sellers, "s1", 4) == (True, "Rating added")
    assert sellers["s1"]["rating"] == [4]


@pytest.mark.parametrize("rating", [1, 5, 2.5])
def test_valid_boundaries(rating):
    sellers = make()
    assert add_seller_rating(sellers, "s1", rating)[0] is True


def test_multiple_ratings():
    sellers = make()
    add_seller_rating(sellers, "s1", 5)
    add_seller_rating(sellers, "s1", 1)
    assert sellers["s1"]["rating"] == [5, 1]


def test_seller_not_found():
    assert add_seller_rating({}, "s1", 5) == (False, "Seller not found")


@pytest.mark.parametrize("rating", [0, 0.5, 5.5, 6, -3])
def test_out_of_range(rating):
    sellers = make()
    assert add_seller_rating(sellers, "s1", rating) == (False, "Rating must be 1-5")
    assert sellers["s1"]["rating"] == []


def test_not_found_checked_before_range():
    assert add_seller_rating({}, "s1", 10) == (False, "Seller not found")


def test_non_numeric_rating_raises():
    with pytest.raises(TypeError):
        add_seller_rating(make(), "s1", "4")


def test_missing_rating_list_raises():
    with pytest.raises(KeyError):
        add_seller_rating({"s1": {}}, "s1", 4)
