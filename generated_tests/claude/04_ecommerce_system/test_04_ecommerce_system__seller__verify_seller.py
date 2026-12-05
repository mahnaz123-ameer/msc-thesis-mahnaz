import pytest
from seller import verify_seller


def test_verify_unverified_seller():
    sellers = {"s1": {"verified": False}}
    assert verify_seller(sellers, "s1") == (True, "Seller verified")
    assert sellers["s1"]["verified"] is True


def test_verify_already_verified_seller():
    sellers = {"s1": {"verified": True}}
    assert verify_seller(sellers, "s1") == (True, "Seller verified")
    assert sellers["s1"]["verified"] is True


def test_verify_seller_without_verified_key():
    sellers = {"s1": {"name": "Shop"}}
    verify_seller(sellers, "s1")
    assert sellers["s1"]["verified"] is True
    assert sellers["s1"]["name"] == "Shop"


def test_verify_does_not_change_active_status():
    sellers = {"s1": {"verified": False, "active": False}}
    verify_seller(sellers, "s1")
    assert sellers["s1"]["active"] is False


def test_verify_does_not_affect_others():
    sellers = {"s1": {"verified": False}, "s2": {"verified": False}}
    verify_seller(sellers, "s1")
    assert sellers["s2"]["verified"] is False


def test_verify_seller_not_found():
    sellers = {"s1": {"verified": False}}
    assert verify_seller(sellers, "s2") == (False, "Seller not found")
    assert sellers == {"s1": {"verified": False}}


def test_verify_empty_sellers():
    assert verify_seller({}, "s1") == (False, "Seller not found")


def test_verify_none_sellers_raises():
    with pytest.raises(TypeError):
        verify_seller(None, "s1")


def test_verify_seller_entry_not_dict_raises():
    with pytest.raises(TypeError):
        verify_seller({"s1": None}, "s1")
