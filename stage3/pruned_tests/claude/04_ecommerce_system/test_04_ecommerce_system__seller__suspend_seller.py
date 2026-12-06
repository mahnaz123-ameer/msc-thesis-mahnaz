import pytest
from seller import suspend_seller


def test_suspend_active_seller():
    sellers = {"s1": {"active": True}}
    assert suspend_seller(sellers, "s1", "fraud") == (True, "Seller suspended")
    assert sellers["s1"]["active"] is False
    assert sellers["s1"]["suspension_reason"] == "fraud"


def test_suspend_overwrites_previous_reason():
    sellers = {"s1": {"active": False, "suspension_reason": "old"}}
    suspend_seller(sellers, "s1", "new")
    assert sellers["s1"]["suspension_reason"] == "new"
    assert sellers["s1"]["active"] is False


def test_suspend_with_empty_reason():
    sellers = {"s1": {"active": True}}
    assert suspend_seller(sellers, "s1", "")[0] is True
    assert sellers["s1"]["suspension_reason"] == ""


def test_suspend_with_none_reason_stored():
    sellers = {"s1": {"active": True}}
    suspend_seller(sellers, "s1", None)
    assert sellers["s1"]["suspension_reason"] is None


def test_suspend_keeps_other_fields():
    sellers = {"s1": {"active": True, "name": "Shop", "verified": True}}
    suspend_seller(sellers, "s1", "policy")
    assert sellers["s1"]["name"] == "Shop"
    assert sellers["s1"]["verified"] is True


def test_suspend_does_not_affect_others():
    sellers = {"s1": {"active": True}, "s2": {"active": True}}
    suspend_seller(sellers, "s1", "fraud")
    assert sellers["s2"] == {"active": True}


def test_suspend_seller_not_found():
    sellers = {"s1": {"active": True}}
    assert suspend_seller(sellers, "s2", "fraud") == (False, "Seller not found")
    assert sellers == {"s1": {"active": True}}


def test_suspend_empty_sellers():
    assert suspend_seller({}, "s1", "x") == (False, "Seller not found")


def test_suspend_none_sellers_raises():
    with pytest.raises(TypeError):
        suspend_seller(None, "s1", "fraud")


def test_suspend_seller_entry_not_dict_raises():
    with pytest.raises(TypeError):
        suspend_seller({"s1": None}, "s1", "fraud")
