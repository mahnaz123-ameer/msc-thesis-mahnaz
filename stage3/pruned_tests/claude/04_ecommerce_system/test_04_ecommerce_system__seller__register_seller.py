import pytest
from seller import register_seller


def test_register_seller():
    sellers = {}
    assert register_seller(sellers, "s1", "Rahim", "Rahim Store", "fashion", "01711111111", "rahim@example.com") == (True, "Seller registered")
    assert sellers["s1"] == {
        "name": "Rahim",
        "shop_name": "Rahim Store",
        "category": "fashion",
        "phone": "01711111111",
        "email": "rahim@example.com",
        "active": True,
        "verified": False,
        "rating": [],
        "total_sales": 0,
        "total_revenue": 0,
        "pending_payout": 0,
    }


def test_rating_lists_independent():
    sellers = {}
    register_seller(sellers, "s1", "A", "A", "c", "1", "a@x")
    register_seller(sellers, "s2", "B", "B", "c", "2", "b@x")
    sellers["s1"]["rating"].append(5)
    assert sellers["s2"]["rating"] == []


def test_minimal_email_with_at():
    assert register_seller({}, "s1", "A", "A", "c", "1", "@")[0] is True


def test_duplicate_seller_id():
    sellers = {"s1": {"name": "Old"}}
    assert register_seller(sellers, "s1", "New", "S", "c", "1", "a@b.com") == (False, "Seller ID already exists")
    assert sellers["s1"] == {"name": "Old"}


def test_email_without_at():
    sellers = {}
    assert register_seller(sellers, "s1", "A", "S", "c", "1", "invalid.com") == (False, "Invalid email")
    assert sellers == {}


def test_empty_email():
    assert register_seller({}, "s1", "A", "S", "c", "1", "") == (False, "Invalid email")


def test_duplicate_checked_before_email():
    assert register_seller({"s1": {}}, "s1", "A", "S", "c", "1", "bad") == (False, "Seller ID already exists")


def test_none_email_raises():
    with pytest.raises(TypeError):
        register_seller({}, "s1", "A", "S", "c", "1", None)
