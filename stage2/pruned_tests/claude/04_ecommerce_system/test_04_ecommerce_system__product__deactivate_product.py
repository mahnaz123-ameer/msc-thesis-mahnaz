import pytest
from product import deactivate_product


def test_deactivate_active_product():
    products = {"p1": {"name": "Phone", "active": True}}
    assert deactivate_product(products, "p1") == (True, "Product deactivated")
    assert products["p1"]["active"] is False


def test_deactivate_already_inactive_product():
    products = {"p1": {"active": False}}
    assert deactivate_product(products, "p1") == (True, "Product deactivated")
    assert products["p1"]["active"] is False


def test_deactivate_product_without_active_key():
    products = {"p1": {"name": "Pen"}}
    assert deactivate_product(products, "p1")[0] is True
    assert products["p1"]["active"] is False


def test_deactivate_keeps_product_in_catalog():
    products = {"p1": {"name": "Phone", "active": True}}
    deactivate_product(products, "p1")
    assert "p1" in products
    assert products["p1"]["name"] == "Phone"


def test_deactivate_does_not_affect_others():
    products = {"p1": {"active": True}, "p2": {"active": True}}
    deactivate_product(products, "p1")
    assert products["p2"]["active"] is True


def test_deactivate_missing_product():
    products = {"p1": {"active": True}}
    assert deactivate_product(products, "p2") == (False, "Product not found")
    assert products == {"p1": {"active": True}}


def test_deactivate_empty_catalog():
    assert deactivate_product({}, "p1") == (False, "Product not found")


def test_deactivate_none_products_raises():
    with pytest.raises(TypeError):
        deactivate_product(None, "p1")


def test_deactivate_product_entry_not_dict_raises():
    with pytest.raises(TypeError):
        deactivate_product({"p1": None}, "p1")
