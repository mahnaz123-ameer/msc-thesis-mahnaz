import pytest
from medicine import add_medicine
from datetime import date


def test_add_medicine_success():
    inv = {}
    exp = date(2027, 1, 1)
    assert add_medicine(inv, "M1", "Paracetamol", "Analgesic", 100, 0.5, exp) == (True, "Medicine added")
    assert inv["M1"] == {
        "name": "Paracetamol", "category": "Analgesic", "stock": 100,
        "unit_price": 0.5, "expiry_date": exp, "reorder_level": 50,
    }


def test_add_medicine_zero_stock_allowed():
    inv = {}
    assert add_medicine(inv, "M1", "X", "C", 0, 1.0, "2027-01-01") == (True, "Medicine added")
    assert inv["M1"]["stock"] == 0


def test_default_reorder_level():
    inv = {}
    add_medicine(inv, "M1", "X", "C", 10, 1, "2027-01-01")
    assert inv["M1"]["reorder_level"] == 50


def test_add_duplicate_medicine():
    inv = {}
    add_medicine(inv, "M1", "X", "C", 10, 1, "2027-01-01")
    assert add_medicine(inv, "M1", "Y", "D", 20, 2, "2028-01-01") == (False, "Medicine already exists")
    assert inv["M1"]["name"] == "X"


def test_negative_stock_rejected():
    inv = {}
    assert add_medicine(inv, "M1", "X", "C", -1, 1, "2027-01-01") == (False, "Invalid stock or price")
    assert inv == {}


def test_zero_price_rejected():
    inv = {}
    assert add_medicine(inv, "M1", "X", "C", 10, 0, "2027-01-01") == (False, "Invalid stock or price")
    assert inv == {}


def test_negative_price_rejected():
    inv = {}
    assert add_medicine(inv, "M1", "X", "C", 10, -5, "2027-01-01") == (False, "Invalid stock or price")


def test_duplicate_checked_before_validation():
    inv = {"M1": {}}
    assert add_medicine(inv, "M1", "X", "C", -1, 0, "2027-01-01") == (False, "Medicine already exists")


def test_add_multiple_medicines():
    inv = {}
    add_medicine(inv, "M1", "X", "C", 10, 1, "2027-01-01")
    add_medicine(inv, "M2", "Y", "C", 10, 1, "2027-01-01")
    assert set(inv) == {"M1", "M2"}


def test_non_numeric_stock_raises():
    with pytest.raises(TypeError):
        add_medicine({}, "M1", "X", "C", "ten", 1, "2027-01-01")
