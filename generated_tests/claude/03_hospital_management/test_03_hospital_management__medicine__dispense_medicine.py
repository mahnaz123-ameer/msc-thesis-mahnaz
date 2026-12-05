import pytest
from medicine import dispense_medicine


def _inv(stock=100):
    return {"M1": {"name": "Para", "stock": stock}}


def test_dispense_success():
    inv = _inv()
    assert dispense_medicine(inv, "M1", 30) == (True, "Medicine dispensed")
    assert inv["M1"]["stock"] == 70


def test_dispense_exact_stock():
    inv = _inv(10)
    assert dispense_medicine(inv, "M1", 10) == (True, "Medicine dispensed")
    assert inv["M1"]["stock"] == 0


def test_dispense_multiple_times():
    inv = _inv(10)
    dispense_medicine(inv, "M1", 3)
    dispense_medicine(inv, "M1", 4)
    assert inv["M1"]["stock"] == 3


def test_dispense_zero_quantity():
    inv = _inv(10)
    assert dispense_medicine(inv, "M1", 0) == (True, "Medicine dispensed")
    assert inv["M1"]["stock"] == 10


def test_dispense_insufficient_stock():
    inv = _inv(5)
    assert dispense_medicine(inv, "M1", 6) == (False, "Insufficient stock")
    assert inv["M1"]["stock"] == 5


def test_dispense_from_empty_stock():
    inv = _inv(0)
    assert dispense_medicine(inv, "M1", 1) == (False, "Insufficient stock")


def test_dispense_medicine_not_found():
    inv = _inv()
    assert dispense_medicine(inv, "M2", 1) == (False, "Medicine not found")


def test_dispense_empty_inventory():
    assert dispense_medicine({}, "M1", 1) == (False, "Medicine not found")


def test_dispense_negative_quantity_increases_stock():
    inv = _inv(10)
    assert dispense_medicine(inv, "M1", -5) == (True, "Medicine dispensed")
    assert inv["M1"]["stock"] == 15


def test_dispense_string_quantity_raises():
    with pytest.raises(TypeError):
        dispense_medicine(_inv(), "M1", "5")
