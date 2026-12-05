import pytest
from seller import add_seller_rating


def test_add_seller_rating_normal():
    sellers = {"sel1": {"rating": []}}
    ok, msg = add_seller_rating(sellers, "sel1", 5)
    assert ok is True
    assert msg == "Rating added"
    assert sellers["sel1"]["rating"] == [5]


def test_add_seller_rating_boundaries():
    sellers = {"sel1": {"rating": []}}
    assert add_seller_rating(sellers, "sel1", 1) == (True, "Rating added")
    assert add_seller_rating(sellers, "sel1", 5) == (True, "Rating added")
    assert sellers["sel1"]["rating"] == [1, 5]


def test_add_seller_rating_seller_not_found():
    ok, msg = add_seller_rating({}, "missing", 4)
    assert ok is False
    assert msg == "Seller not found"


@pytest.mark.parametrize("rating", [0, -1, 0.9, 5.1, 6])
def test_add_seller_rating_out_of_range(rating):
    sellers = {"sel1": {"rating": []}}
    ok, msg = add_seller_rating(sellers, "sel1", rating)
    assert ok is False
    assert msg == "Rating must be 1-5"
    assert sellers["sel1"]["rating"] == []


def test_add_seller_rating_invalid_type():
    sellers = {"sel1": {"rating": []}}
    with pytest.raises(TypeError):
        add_seller_rating(sellers, "sel1", "5")
