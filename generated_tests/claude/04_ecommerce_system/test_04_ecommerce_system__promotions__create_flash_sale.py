import pytest
from promotions import create_flash_sale


def test_create_sale():
    sales = {}
    assert create_flash_sale(sales, "s1", ["p1", "p2"], 30, 50) == (True, "Flash sale created")
    assert sales["s1"] == {
        "products": ["p1", "p2"],
        "discount": 30,
        "stock_limit": 50,
        "sold": 0,
        "active": True,
    }


def test_max_discount_90_allowed():
    assert create_flash_sale({}, "s1", ["p1"], 90, 10)[0] is True


def test_small_discount_allowed():
    assert create_flash_sale({}, "s1", ["p1"], 0.5, 10)[0] is True


def test_empty_product_list_allowed():
    sales = {}
    assert create_flash_sale(sales, "s1", [], 10, 10)[0] is True
    assert sales["s1"]["products"] == []


def test_duplicate_sale_id():
    sales = {"s1": {"discount": 10}}
    assert create_flash_sale(sales, "s1", ["p1"], 20, 10) == (False, "Sale ID exists")
    assert sales["s1"] == {"discount": 10}


def test_zero_discount_invalid():
    sales = {}
    assert create_flash_sale(sales, "s1", ["p1"], 0, 10) == (False, "Invalid discount")
    assert sales == {}


def test_negative_discount_invalid():
    assert create_flash_sale({}, "s1", ["p1"], -10, 10) == (False, "Invalid discount")


def test_discount_above_90_invalid():
    assert create_flash_sale({}, "s1", ["p1"], 91, 10) == (False, "Invalid discount")


def test_duplicate_checked_before_discount():
    assert create_flash_sale({"s1": {}}, "s1", ["p1"], 0, 10) == (False, "Sale ID exists")


def test_non_numeric_discount_raises():
    with pytest.raises(TypeError):
        create_flash_sale({}, "s1", ["p1"], "20", 10)
