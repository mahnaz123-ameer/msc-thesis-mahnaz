import pytest
from promotions import is_flash_sale_active


def test_is_flash_sale_active_true():
    sales = {"s1": {"active": True, "sold": 3, "stock_limit": 5}}
    assert is_flash_sale_active(sales, "s1") is True


def test_is_flash_sale_active_missing():
    assert is_flash_sale_active({}, "s1") is False


def test_is_flash_sale_active_inactive_flag():
    sales = {"s1": {"active": False, "sold": 0, "stock_limit": 5}}
    assert is_flash_sale_active(sales, "s1") is False


def test_is_flash_sale_active_stock_exhausted():
    sales = {"s1": {"active": True, "sold": 5, "stock_limit": 5}}
    assert is_flash_sale_active(sales, "s1") is False
    sales["s1"]["sold"] = 6
    assert is_flash_sale_active(sales, "s1") is False


def test_is_flash_sale_active_missing_keys():
    with pytest.raises(KeyError):
        is_flash_sale_active({"s1": {}}, "s1")
