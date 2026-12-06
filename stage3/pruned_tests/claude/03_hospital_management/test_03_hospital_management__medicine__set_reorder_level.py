import pytest
from medicine import set_reorder_level


def _inv():
    return {"M1": {"name": "X", "stock": 10, "reorder_level": 50}}


def test_set_reorder_level_success():
    inv = _inv()
    assert set_reorder_level(inv, "M1", 20) == (True, "Reorder level updated")
    assert inv["M1"]["reorder_level"] == 20


def test_set_reorder_level_zero():
    inv = _inv()
    assert set_reorder_level(inv, "M1", 0) == (True, "Reorder level updated")
    assert inv["M1"]["reorder_level"] == 0


def test_set_reorder_level_large():
    inv = _inv()
    set_reorder_level(inv, "M1", 10**6)
    assert inv["M1"]["reorder_level"] == 10**6


def test_set_reorder_level_float():
    inv = _inv()
    assert set_reorder_level(inv, "M1", 12.5)[0] is True
    assert inv["M1"]["reorder_level"] == 12.5


def test_negative_level_rejected():
    inv = _inv()
    assert set_reorder_level(inv, "M1", -1) == (False, "Reorder level cannot be negative")
    assert inv["M1"]["reorder_level"] == 50


def test_medicine_not_found():
    assert set_reorder_level(_inv(), "M2", 10) == (False, "Medicine not found")


def test_empty_inventory():
    assert set_reorder_level({}, "M1", 10) == (False, "Medicine not found")


def test_not_found_checked_before_negative():
    assert set_reorder_level({}, "M1", -5) == (False, "Medicine not found")


def test_sets_key_when_missing():
    inv = {"M1": {"name": "X"}}
    set_reorder_level(inv, "M1", 5)
    assert inv["M1"]["reorder_level"] == 5


def test_string_level_raises():
    with pytest.raises(TypeError):
        set_reorder_level(_inv(), "M1", "10")
