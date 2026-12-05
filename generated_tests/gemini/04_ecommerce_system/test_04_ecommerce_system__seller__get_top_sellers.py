import pytest
from seller import get_top_sellers


def test_get_top_sellers_normal():
    sellers = {
        "s1": {"active": True, "total_revenue": 500},
        "s2": {"active": True, "total_revenue": 1200},
        "s3": {"active": False, "total_revenue": 5000},
        "s4": {"active": True, "total_revenue": 800},
    }
    assert get_top_sellers(sellers, top_n=2) == [("s2", 1200), ("s4", 800)]


def test_get_top_sellers_default_top_n_and_empty():
    assert get_top_sellers({}) == []
    sellers = {f"s{i}": {"active": True, "total_revenue": i * 10} for i in range(15)}
    res = get_top_sellers(sellers)
    assert len(res) == 10
    assert res[0] == ("s14", 140)
    assert res[-1] == ("s5", 50)


def test_get_top_sellers_zero_top_n():
    sellers = {"s1": {"active": True, "total_revenue": 100}}
    assert get_top_sellers(sellers, top_n=0) == []


def test_get_top_sellers_missing_key():
    with pytest.raises(KeyError):
        get_top_sellers({"s1": {"active": True}})
