import pytest
from seller import get_verified_sellers


def test_get_verified_sellers_filters_correctly():
    sellers = {
        "s1": {"verified": True, "active": True, "name": "A"},
        "s2": {"verified": False, "active": True, "name": "B"},
        "s3": {"verified": True, "active": False, "name": "C"},
        "s4": {"verified": False, "active": False, "name": "D"},
    }
    res = get_verified_sellers(sellers)
    assert list(res.keys()) == ["s1"]
    assert res["s1"]["name"] == "A"


def test_get_verified_sellers_empty():
    assert get_verified_sellers({}) == {}


def test_get_verified_sellers_none_verified():
    sellers = {"s1": {"verified": False, "active": True}}
    assert get_verified_sellers(sellers) == {}


def test_get_verified_sellers_missing_key():
    with pytest.raises(KeyError):
        get_verified_sellers({"s1": {"verified": True}})
