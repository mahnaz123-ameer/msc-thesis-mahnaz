import pytest
from seller import add_sale


def make_sellers():
    return {
        "s1": {"total_sales": 0, "total_revenue": 0, "pending_payout": 0},
        "s2": {"total_sales": 3, "total_revenue": 500, "pending_payout": 400},
    }


def test_add_sale_success_message():
    sellers = make_sellers()
    ok, msg = add_sale(sellers, "s1", 1000, "electronics")
    assert ok is True
    assert msg == "Sale recorded. Payout: 920.0"


def test_add_sale_updates_counters():
    sellers = make_sellers()
    add_sale(sellers, "s1", 1000, "electronics")
    assert sellers["s1"]["total_sales"] == 1
    assert sellers["s1"]["total_revenue"] == 1000
    assert sellers["s1"]["pending_payout"] == 920.0


def test_add_sale_accumulates_on_existing_values():
    sellers = make_sellers()
    add_sale(sellers, "s2", 100, "books")
    assert sellers["s2"]["total_sales"] == 4
    assert sellers["s2"]["total_revenue"] == 600
    assert sellers["s2"]["pending_payout"] == 490.0


def test_add_multiple_sales():
    sellers = make_sellers()
    add_sale(sellers, "s1", 100, "food")
    add_sale(sellers, "s1", 200, "beauty")
    assert sellers["s1"]["total_sales"] == 2
    assert sellers["s1"]["total_revenue"] == 300
    assert sellers["s1"]["pending_payout"] == pytest.approx(95 + 170)


def test_add_sale_unknown_category_uses_default_rate():
    sellers = make_sellers()
    ok, msg = add_sale(sellers, "s1", 1000, "toys")
    assert ok is True
    assert sellers["s1"]["pending_payout"] == 900.0


def test_add_sale_zero_amount():
    sellers = make_sellers()
    ok, _ = add_sale(sellers, "s1", 0, "clothing")
    assert ok is True
    assert sellers["s1"]["total_sales"] == 1
    assert sellers["s1"]["pending_payout"] == 0


def test_add_sale_does_not_affect_other_sellers():
    sellers = make_sellers()
    add_sale(sellers, "s1", 1000, "electronics")
    assert sellers["s2"] == make_sellers()["s2"]


def test_add_sale_seller_not_found():
    sellers = make_sellers()
    assert add_sale(sellers, "s9", 100, "books") == (False, "Seller not found")
    assert sellers == make_sellers()


def test_add_sale_missing_fields_raises():
    with pytest.raises(KeyError):
        add_sale({"s1": {}}, "s1", 100, "books")


def test_add_sale_none_category_raises():
    with pytest.raises(AttributeError):
        add_sale(make_sellers(), "s1", 100, None)


def test_add_sale_none_sellers_raises():
    with pytest.raises(TypeError):
        add_sale(None, "s1", 100, "books")
