import pytest
from promotions import apply_flash_sale_discount


def test_apply_flash_sale_discount_normal():
    sales = {"s1": {"active": True, "sold": 2, "stock_limit": 10, "discount": 25}}
    price, msg = apply_flash_sale_discount(sales, "s1", 100.0)
    assert price == 75.0
    assert msg == "Flash sale price applied"


def test_apply_flash_sale_discount_rounding():
    sales = {"s1": {"active": True, "sold": 0, "stock_limit": 5, "discount": 33}}
    price, msg = apply_flash_sale_discount(sales, "s1", 19.99)
    assert price == round(19.99 * (1 - 33 / 100), 2)
    assert msg == "Flash sale price applied"


def test_apply_flash_sale_discount_sale_not_found():
    price, msg = apply_flash_sale_discount({}, "missing", 50.0)
    assert price is None
    assert msg == "Sale not found"


def test_apply_flash_sale_discount_inactive_sale():
    sales = {"s1": {"active": False, "sold": 0, "stock_limit": 10, "discount": 20}}
    price, msg = apply_flash_sale_discount(sales, "s1", 100.0)
    assert price is None
    assert msg == "Sale ended"


def test_apply_flash_sale_discount_stock_exhausted_equal():
    sales = {"s1": {"active": True, "sold": 10, "stock_limit": 10, "discount": 20}}
    price, msg = apply_flash_sale_discount(sales, "s1", 100.0)
    assert price is None
    assert msg == "Sale stock exhausted"


def test_apply_flash_sale_discount_stock_exhausted_exceeded():
    sales = {"s1": {"active": True, "sold": 12, "stock_limit": 10, "discount": 20}}
    price, msg = apply_flash_sale_discount(sales, "s1", 100.0)
    assert price is None
    assert msg == "Sale stock exhausted"


def test_apply_flash_sale_discount_zero_price_and_zero_discount():
    sales = {"s1": {"active": True, "sold": 0, "stock_limit": 1, "discount": 0}}
    price, msg = apply_flash_sale_discount(sales, "s1", 0.0)
    assert price == 0.0
    assert msg == "Flash sale price applied"


def test_apply_flash_sale_discount_invalid_price_type():
    sales = {"s1": {"active": True, "sold": 0, "stock_limit": 5, "discount": 10}}
    with pytest.raises(TypeError):
        apply_flash_sale_discount(sales, "s1", "invalid")
