import pytest
from seller import get_verified_sellers


def test_only_verified_and_active():
    sellers = {
        "a": {"verified": True, "active": True},
        "b": {"verified": False, "active": True},
        "c": {"verified": True, "active": False},
        "d": {"verified": False, "active": False},
    }
    result = get_verified_sellers(sellers)
    assert result == {"a": sellers["a"]}
    assert result["a"] is sellers["a"]


def test_all_qualify():
    sellers = {"a": {"verified": True, "active": True}, "b": {"verified": True, "active": True}}
    assert get_verified_sellers(sellers) == sellers


def test_none_qualify():
    assert get_verified_sellers({"a": {"verified": False, "active": True}}) == {}


def test_empty():
    assert get_verified_sellers({}) == {}


def test_missing_active_on_verified_raises():
    with pytest.raises(KeyError):
        get_verified_sellers({"a": {"verified": True}})


def test_missing_verified_raises():
    with pytest.raises(KeyError):
        get_verified_sellers({"a": {"active": True}})
