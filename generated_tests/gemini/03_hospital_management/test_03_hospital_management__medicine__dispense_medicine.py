import pytest
from medicine import dispense_medicine


def test_dispense_medicine_success():
    inventory = {"MED1": {"stock": 50, "unit_price": 2.0}}
    ok, msg = dispense_medicine(inventory, "MED1", 15)
    assert ok is True
    assert msg == "Medicine dispensed"
    assert inventory["MED1"]["stock"] == 35


def test_dispense_medicine_exact_stock():
    inventory = {"MED1": {"stock": 10}}
    ok, msg = dispense_medicine(inventory, "MED1", 10)
    assert ok is True
    assert msg == "Medicine dispensed"
    assert inventory["MED1"]["stock"] == 0


def test_dispense_medicine_zero_quantity():
    inventory = {"MED1": {"stock": 10}}
    ok, msg = dispense_medicine(inventory, "MED1", 0)
    assert ok is True
    assert msg == "Medicine dispensed"
    assert inventory["MED1"]["stock"] == 10


def test_dispense_medicine_not_found():
    inventory = {"MED1": {"stock": 10}}
    ok, msg = dispense_medicine(inventory, "UNKNOWN", 1)
    assert ok is False
    assert msg == "Medicine not found"


def test_dispense_medicine_empty_inventory():
    ok, msg = dispense_medicine({}, "MED1", 1)
    assert ok is False
    assert msg == "Medicine not found"


def test_dispense_medicine_insufficient_stock():
    inventory = {"MED1": {"stock": 5}}
    ok, msg = dispense_medicine(inventory, "MED1", 6)
    assert ok is False
    assert msg == "Insufficient stock"
    assert inventory["MED1"]["stock"] == 5
