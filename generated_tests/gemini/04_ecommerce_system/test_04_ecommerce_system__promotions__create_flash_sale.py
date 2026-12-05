import pytest
from promotions import create_flash_sale


def test_create_flash_sale_normal():
    sales = {}
    ok, msg = create_flash_sale(sales, "s1", ["p1", "p2"], 30, 50)
    assert ok is True
    assert msg == "Flash sale created"
    assert sales["s1"] == {
        "products": ["p1", "p2"],
        "discount": 30,
        "stock_limit": 50,
        "sold": 0,
        "active": True,
    }


def test_create_flash_sale_boundary_90_percent():
    sales = {}
    ok, msg = create_flash_sale(sales, "s1", ["p1"], 90, 1)
    assert ok is True
    assert msg == "Flash sale created"


def test_create_flash_sale_duplicate_id():
    sales = {"s1": {"active": True}}
    ok, msg = create_flash_sale(sales, "s1", ["p1"], 20, 10)
    assert ok is False
    assert msg == "Sale ID exists"


@pytest.mark.parametrize("discount", [0, -10, 91, 150])
def test_create_flash_sale_invalid_discount(discount):
    sales = {}
    ok, msg = create_flash_sale(sales, "s1", ["p1"], discount, 10)
    assert ok is False
    assert msg == "Invalid discount"
    assert "s1" not in sales


def test_create_flash_sale_invalid_type():
    with pytest.raises(TypeError):
        create_flash_sale({}, "s1", ["p1"], "20", 10)
