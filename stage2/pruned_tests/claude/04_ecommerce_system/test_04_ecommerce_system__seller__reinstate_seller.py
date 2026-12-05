import pytest
from seller import reinstate_seller


def test_reinstate_suspended_seller():
    sellers = {"s1": {"active": False, "suspension_reason": "fraud"}}
    assert reinstate_seller(sellers, "s1") == (True, "Seller reinstated")
    assert sellers["s1"]["active"] is True


def test_reinstate_already_active_seller():
    sellers = {"s1": {"active": True}}
    assert reinstate_seller(sellers, "s1") == (True, "Seller reinstated")
    assert sellers["s1"]["active"] is True


def test_reinstate_seller_without_active_key():
    sellers = {"s1": {"name": "Shop"}}
    reinstate_seller(sellers, "s1")
    assert sellers["s1"]["active"] is True
    assert sellers["s1"]["name"] == "Shop"


def test_reinstate_keeps_other_fields():
    sellers = {"s1": {"active": False, "suspension_reason": "late shipping"}}
    reinstate_seller(sellers, "s1")
    assert sellers["s1"]["suspension_reason"] == "late shipping"


def test_reinstate_does_not_affect_others():
    sellers = {"s1": {"active": False}, "s2": {"active": False}}
    reinstate_seller(sellers, "s1")
    assert sellers["s2"]["active"] is False


def test_reinstate_seller_not_found():
    sellers = {"s1": {"active": False}}
    assert reinstate_seller(sellers, "s2") == (False, "Seller not found")
    assert sellers == {"s1": {"active": False}}


def test_reinstate_empty_sellers():
    assert reinstate_seller({}, "s1") == (False, "Seller not found")


def test_reinstate_none_sellers_raises():
    with pytest.raises(TypeError):
        reinstate_seller(None, "s1")


def test_reinstate_seller_entry_not_dict_raises():
    with pytest.raises(TypeError):
        reinstate_seller({"s1": None}, "s1")
