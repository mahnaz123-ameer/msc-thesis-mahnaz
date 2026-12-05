import pytest
from promotions import is_flash_sale_active


def sales(active=True, sold=0, stock_limit=10):
    return {"s1": {"active": active, "sold": sold, "stock_limit": stock_limit}}


def test_active_with_stock():
    assert is_flash_sale_active(sales(), "s1") is True


def test_one_remaining():
    assert is_flash_sale_active(sales(sold=9), "s1") is True


def test_sold_out():
    assert is_flash_sale_active(sales(sold=10), "s1") is False


def test_oversold():
    assert is_flash_sale_active(sales(sold=11), "s1") is False


def test_inactive():
    assert is_flash_sale_active(sales(active=False), "s1") is False


def test_not_found():
    assert is_flash_sale_active({}, "s1") is False


def test_zero_stock_limit():
    assert is_flash_sale_active(sales(stock_limit=0), "s1") is False


def test_missing_sold_key_raises():
    with pytest.raises(KeyError):
        is_flash_sale_active({"s1": {"active": True, "stock_limit": 5}}, "s1")
