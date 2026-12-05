import pytest
from product import get_best_selling_products


def p(sold, active=True):
    return {"sold_count": sold, "active": active}


def test_sorted_by_sold_count_desc():
    products = {"a": p(5), "b": p(20), "c": p(10)}
    assert get_best_selling_products(products) == [("b", 20), ("c", 10), ("a", 5)]


def test_inactive_excluded():
    products = {"a": p(100, active=False), "b": p(1)}
    assert get_best_selling_products(products) == [("b", 1)]


def test_top_n_limit():
    products = {"a": p(1), "b": p(2), "c": p(3)}
    assert get_best_selling_products(products, top_n=2) == [("c", 3), ("b", 2)]


def test_default_top_n_ten():
    products = {f"p{i}": p(i) for i in range(15)}
    result = get_best_selling_products(products)
    assert len(result) == 10
    assert result[0] == ("p14", 14)


def test_top_n_zero():
    assert get_best_selling_products({"a": p(1)}, top_n=0) == []


def test_ties_keep_insertion_order():
    products = {"a": p(5), "b": p(5), "c": p(5)}
    assert get_best_selling_products(products) == [("a", 5), ("b", 5), ("c", 5)]


def test_empty():
    assert get_best_selling_products({}) == []


def test_all_inactive():
    assert get_best_selling_products({"a": p(1, False)}) == []


def test_missing_active_raises():
    with pytest.raises(KeyError):
        get_best_selling_products({"a": {"sold_count": 1}})
