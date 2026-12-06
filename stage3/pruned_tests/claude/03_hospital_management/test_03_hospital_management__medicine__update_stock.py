import pytest
from medicine import update_stock


def _inv(stock=10):
    return {"M1": {"name": "X", "stock": stock}}


def test_add_stock():
    inv = _inv()
    assert update_stock(inv, "M1", 5) == (True, "Stock updated to 15")
    assert inv["M1"]["stock"] == 15


def test_subtract_stock():
    inv = _inv()
    assert update_stock(inv, "M1", -4) == (True, "Stock updated to 6")
    assert inv["M1"]["stock"] == 6


def test_subtract_to_zero():
    inv = _inv()
    assert update_stock(inv, "M1", -10) == (True, "Stock updated to 0")
    assert inv["M1"]["stock"] == 0


def test_zero_change():
    inv = _inv()
    assert update_stock(inv, "M1", 0) == (True, "Stock updated to 10")


def test_insufficient_stock():
    inv = _inv()
    assert update_stock(inv, "M1", -11) == (False, "Insufficient stock")
    assert inv["M1"]["stock"] == 10


def test_medicine_not_found():
    assert update_stock(_inv(), "M2", 5) == (False, "Medicine not found")


def test_empty_inventory():
    assert update_stock({}, "M1", 5) == (False, "Medicine not found")


def test_sequential_updates():
    inv = _inv()
    update_stock(inv, "M1", 5)
    update_stock(inv, "M1", -3)
    assert inv["M1"]["stock"] == 12


def test_float_quantity():
    inv = _inv()
    assert update_stock(inv, "M1", 2.5) == (True, "Stock updated to 12.5")


def test_string_quantity_raises():
    with pytest.raises(TypeError):
        update_stock(_inv(), "M1", "5")
