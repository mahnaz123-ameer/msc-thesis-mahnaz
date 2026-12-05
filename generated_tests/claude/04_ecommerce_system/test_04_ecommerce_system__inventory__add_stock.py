import pytest
from inventory import add_stock


def test_add_new_product_default_warehouse():
    inv = {}
    ok, msg = add_stock(inv, "P1", 10)
    assert ok is True
    assert msg == "10 units added"
    assert inv == {"P1": {"main": 10}}


def test_add_accumulates():
    inv = {"P1": {"main": 5}}
    add_stock(inv, "P1", 3)
    assert inv["P1"]["main"] == 8


def test_add_to_specific_warehouse():
    inv = {"P1": {"main": 5}}
    ok, _ = add_stock(inv, "P1", 7, "east")
    assert ok is True
    assert inv["P1"] == {"main": 5, "east": 7}


def test_new_product_specific_warehouse():
    inv = {}
    add_stock(inv, "P2", 4, warehouse_id="west")
    assert inv == {"P2": {"west": 4}}


def test_zero_quantity_rejected():
    inv = {}
    assert add_stock(inv, "P1", 0) == (False, "Quantity must be positive")
    assert inv == {}


def test_negative_quantity_rejected():
    inv = {"P1": {"main": 5}}
    assert add_stock(inv, "P1", -2) == (False, "Quantity must be positive")
    assert inv["P1"]["main"] == 5


def test_quantity_one():
    inv = {}
    assert add_stock(inv, "P1", 1) == (True, "1 units added")


def test_float_quantity():
    inv = {}
    ok, msg = add_stock(inv, "P1", 2.5)
    assert ok is True
    assert inv["P1"]["main"] == 2.5
    assert msg == "2.5 units added"


def test_other_products_untouched():
    inv = {"P1": {"main": 1}, "P2": {"main": 2}}
    add_stock(inv, "P1", 5)
    assert inv["P2"] == {"main": 2}


def test_none_quantity_raises():
    with pytest.raises(TypeError):
        add_stock({}, "P1", None)


def test_string_quantity_raises():
    with pytest.raises(TypeError):
        add_stock({}, "P1", "5")
