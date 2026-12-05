import pytest
from promotions import apply_flash_sale_discount


def sale(discount=20, active=True, sold=0, stock_limit=100):
    return {"s1": {"discount": discount, "active": active, "sold": sold, "stock_limit": stock_limit}}


def test_discount_applied():
    assert apply_flash_sale_discount(sale(), "s1", 1000) == (800.0, "Flash sale price applied")


def test_rounding():
    price, _ = apply_flash_sale_discount(sale(discount=15), "s1", 999.99)
    assert price == 849.99


def test_zero_discount():
    assert apply_flash_sale_discount(sale(discount=0), "s1", 500)[0] == 500


def test_hundred_percent_discount():
    assert apply_flash_sale_discount(sale(discount=100), "s1", 500)[0] == 0


def test_one_left_in_stock():
    assert apply_flash_sale_discount(sale(sold=99, stock_limit=100), "s1", 100)[0] == 80.0


def test_sale_not_found():
    assert apply_flash_sale_discount({}, "s1", 100) == (None, "Sale not found")


def test_inactive_sale():
    assert apply_flash_sale_discount(sale(active=False), "s1", 100) == (None, "Sale ended")


def test_stock_exhausted_exactly():
    assert apply_flash_sale_discount(sale(sold=100, stock_limit=100), "s1", 100) == (None, "Sale stock exhausted")


def test_stock_oversold():
    assert apply_flash_sale_discount(sale(sold=150, stock_limit=100), "s1", 100) == (None, "Sale stock exhausted")


def test_inactive_checked_before_stock():
    assert apply_flash_sale_discount(sale(active=False, sold=100), "s1", 100) == (None, "Sale ended")


def test_does_not_modify_sale():
    sales = sale()
    apply_flash_sale_discount(sales, "s1", 100)
    assert sales["s1"]["sold"] == 0


def test_non_numeric_price_raises():
    with pytest.raises(TypeError):
        apply_flash_sale_discount(sale(), "s1", "100")
