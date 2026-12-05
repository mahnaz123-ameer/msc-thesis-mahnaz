import pytest
from product import get_top_rated_products


def p(ratings, active=True):
    return {"ratings": ratings, "active": active}


def test_sorted_by_average_rating():
    products = {"a": p([3, 3]), "b": p([5, 5]), "c": p([4])}
    assert get_top_rated_products(products) == [("b", 5.0), ("c", 4.0), ("a", 3.0)]


def test_unrated_products_have_zero_and_sort_last():
    products = {"a": p([]), "b": p([2])}
    assert get_top_rated_products(products) == [("b", 2.0), ("a", 0.0)]


def test_inactive_excluded():
    products = {"a": p([5], active=False), "b": p([1])}
    assert get_top_rated_products(products) == [("b", 1.0)]


def test_top_n():
    products = {"a": p([1]), "b": p([2]), "c": p([3])}
    assert get_top_rated_products(products, top_n=1) == [("c", 3.0)]


def test_default_top_n_ten():
    products = {f"p{i}": p([1 + (i % 5)]) for i in range(12)}
    assert len(get_top_rated_products(products)) == 10


def test_average_is_rounded():
    products = {"a": p([5, 4, 4])}
    assert get_top_rated_products(products) == [("a", 4.33)]


def test_ties_keep_insertion_order():
    products = {"a": p([4]), "b": p([4])}
    assert [pid for pid, _ in get_top_rated_products(products)] == ["a", "b"]


def test_empty():
    assert get_top_rated_products({}) == []


def test_top_n_zero():
    assert get_top_rated_products({"a": p([5])}, top_n=0) == []


def test_missing_active_raises():
    with pytest.raises(KeyError):
        get_top_rated_products({"a": {"ratings": [5]}})
