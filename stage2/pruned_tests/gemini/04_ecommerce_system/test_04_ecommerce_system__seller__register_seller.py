import pytest
from seller import register_seller


def test_register_seller_normal():
    sellers = {}
    ok, msg = register_seller(
        sellers, "s1", "Alice", "Alice Shop", "Books", "1234567890", "alice@example.com"
    )
    assert ok is True
    assert msg == "Seller registered"
    assert sellers["s1"] == {
        "name": "Alice",
        "shop_name": "Alice Shop",
        "category": "Books",
        "phone": "1234567890",
        "email": "alice@example.com",
        "active": True,
        "verified": False,
        "rating": [],
        "total_sales": 0,
        "total_revenue": 0,
        "pending_payout": 0,
    }


def test_register_seller_duplicate_id():
    sellers = {"s1": {}}
    ok, msg = register_seller(
        sellers, "s1", "Bob", "Bob Shop", "Tech", "999", "bob@example.com"
    )
    assert ok is False
    assert msg == "Seller ID already exists"


def test_register_seller_invalid_email():
    sellers = {}
    ok, msg = register_seller(
        sellers, "s1", "Bob", "Bob Shop", "Tech", "999", "bob.example.com"
    )
    assert ok is False
    assert msg == "Invalid email"
    assert "s1" not in sellers


def test_register_seller_non_iterable_email():
    with pytest.raises(TypeError):
        register_seller({}, "s1", "Bob", "Bob Shop", "Tech", "999", None)
