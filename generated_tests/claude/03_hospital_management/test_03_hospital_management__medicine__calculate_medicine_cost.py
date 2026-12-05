import pytest
from medicine import calculate_medicine_cost


def _inv():
    return {"M1": {"name": "Para", "unit_price": 2.5}, "M2": {"unit_price": 0.333}}


def test_basic_cost():
    assert calculate_medicine_cost(_inv(), "M1", 4) == 10.0


def test_single_unit():
    assert calculate_medicine_cost(_inv(), "M1", 1) == 2.5


def test_rounding():
    assert calculate_medicine_cost(_inv(), "M2", 3) == 1.0
    assert calculate_medicine_cost(_inv(), "M2", 7) == 2.33


def test_fractional_quantity():
    assert calculate_medicine_cost(_inv(), "M1", 0.5) == 1.25


def test_large_quantity():
    assert calculate_medicine_cost(_inv(), "M1", 10000) == 25000.0


def test_missing_medicine_returns_none():
    assert calculate_medicine_cost(_inv(), "M99", 1) is None


def test_empty_inventory_returns_none():
    assert calculate_medicine_cost({}, "M1", 1) is None


def test_zero_quantity_returns_none():
    assert calculate_medicine_cost(_inv(), "M1", 0) is None


def test_negative_quantity_returns_none():
    assert calculate_medicine_cost(_inv(), "M1", -2) is None


def test_does_not_modify_inventory():
    inv = _inv()
    calculate_medicine_cost(inv, "M1", 3)
    assert inv == _inv()


def test_missing_unit_price_raises():
    with pytest.raises(KeyError):
        calculate_medicine_cost({"M1": {}}, "M1", 1)


def test_string_quantity_raises():
    with pytest.raises(TypeError):
        calculate_medicine_cost(_inv(), "M1", "3")
