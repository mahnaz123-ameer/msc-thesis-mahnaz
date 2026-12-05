import pytest
from seller import get_top_sellers


def s(revenue, active=True):
    return {"total_revenue": revenue, "active": active}


def test_sorted_by_revenue():
    sellers = {"a": s(100), "b": s(500), "c": s(300)}
    assert get_top_sellers(sellers) == [("b", 500), ("c", 300), ("a", 100)]


def test_inactive_excluded():
    sellers = {"a": s(10000, active=False), "b": s(1)}
    assert get_top_sellers(sellers) == [("b", 1)]


def test_top_n():
    sellers = {"a": s(1), "b": s(2), "c": s(3)}
    assert get_top_sellers(sellers, top_n=2) == [("c", 3), ("b", 2)]


def test_default_top_n_ten():
    sellers = {f"s{i}": s(i) for i in range(20)}
    result = get_top_sellers(sellers)
    assert len(result) == 10
    assert result[0] == ("s19", 19)
    assert result[-1] == ("s10", 10)


def test_top_n_zero():
    assert get_top_sellers({"a": s(1)}, top_n=0) == []


def test_ties_preserve_insertion_order():
    sellers = {"a": s(5), "b": s(5)}
    assert get_top_sellers(sellers) == [("a", 5), ("b", 5)]


def test_empty():
    assert get_top_sellers({}) == []


def test_missing_revenue_raises():
    with pytest.raises(KeyError):
        get_top_sellers({"a": {"active": True}})
