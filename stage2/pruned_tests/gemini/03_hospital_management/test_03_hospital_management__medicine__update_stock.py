import pytest
from medicine import update_stock


def test_update_stock_add_and_subtract():
    inventory = {"M1": {"name": "Paracetamol", "stock": 20}}
    ok, msg = update_stock(inventory, "M1", 15)
    assert ok is True
    assert msg == "Stock updated to 35"
    assert inventory["M1"]["stock"] == 35

    ok, msg = update_stock(inventory, "M1", -10)
    assert ok is True
    assert msg == "Stock updated to 25"
    assert inventory["M1"]["stock"] == 25


def test_update_stock_zero_and_exact_depletion():
    inventory = {"M1": {"name": "Paracetamol", "stock": 10}}
    ok, msg = update_stock(inventory, "M1", 0)
    assert ok is True
    assert msg == "Stock updated to 10"

    ok, msg = update_stock(inventory, "M1", -10)
    assert ok is True
    assert msg == "Stock updated to 0"
    assert inventory["M1"]["stock"] == 0


def test_update_stock_insufficient():
    inventory = {"M1": {"name": "Paracetamol", "stock": 5}}
    ok, msg = update_stock(inventory, "M1", -6)
    assert ok is False
    assert msg == "Insufficient stock"
    assert inventory["M1"]["stock"] == 5


def test_update_stock_medicine_not_found():
    inventory = {}
    ok, msg = update_stock(inventory, "M1", 5)
    assert ok is False
    assert msg == "Medicine not found"


def test_update_stock_invalid_inputs():
    with pytest.raises(TypeError):
        update_stock(None, "M1", 5)
    inventory = {"M1": {"name": "Paracetamol", "stock": 5}}
    with pytest.raises(TypeError):
        update_stock(inventory, "M1", None)
    with pytest.raises(TypeError):
        update_stock(inventory, "M1", "5")
