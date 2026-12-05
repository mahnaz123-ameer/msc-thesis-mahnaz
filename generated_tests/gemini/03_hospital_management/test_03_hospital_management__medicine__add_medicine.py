import datetime
import pytest
from medicine import add_medicine


def test_add_medicine_success():
    inventory = {}
    expiry = datetime.date(2027, 12, 31)
    ok, msg = add_medicine(inventory, "MED1", "Amoxicillin", "Antibiotic", 100, 2.5, expiry)
    assert ok is True
    assert msg == "Medicine added"
    assert inventory["MED1"] == {
        "name": "Amoxicillin",
        "category": "Antibiotic",
        "stock": 100,
        "unit_price": 2.5,
        "expiry_date": expiry,
        "reorder_level": 50,
    }


def test_add_medicine_zero_stock_allowed():
    inventory = {}
    ok, msg = add_medicine(inventory, "MED2", "Ibuprofen", "Analgesic", 0, 1.0, "2028-01-01")
    assert ok is True
    assert msg == "Medicine added"
    assert inventory["MED2"]["stock"] == 0


def test_add_medicine_duplicate_id():
    existing = {
        "name": "Existing",
        "category": "General",
        "stock": 20,
        "unit_price": 5.0,
        "expiry_date": "2027-01-01",
        "reorder_level": 50,
    }
    inventory = {"MED1": existing.copy()}
    ok, msg = add_medicine(inventory, "MED1", "New", "Other", 10, 3.0, "2028-01-01")
    assert ok is False
    assert msg == "Medicine already exists"
    assert inventory["MED1"] == existing


def test_add_medicine_negative_stock():
    inventory = {}
    ok, msg = add_medicine(inventory, "MED1", "Aspirin", "Analgesic", -1, 1.5, "2027-05-01")
    assert ok is False
    assert msg == "Invalid stock or price"
    assert "MED1" not in inventory


def test_add_medicine_zero_or_negative_price():
    inventory = {}
    ok_zero, msg_zero = add_medicine(inventory, "MED1", "Aspirin", "Analgesic", 10, 0, "2027-05-01")
    ok_neg, msg_neg = add_medicine(inventory, "MED2", "Aspirin", "Analgesic", 10, -2.5, "2027-05-01")
    assert ok_zero is False
    assert msg_zero == "Invalid stock or price"
    assert ok_neg is False
    assert msg_neg == "Invalid stock or price"
    assert inventory == {}
