import pytest
from medicine import set_reorder_level


def test_set_reorder_level_normal():
    inventory = {"M1": {"name": "Paracetamol", "reorder_level": 10}}
    ok, msg = set_reorder_level(inventory, "M1", 25)
    assert ok is True
    assert msg == "Reorder level updated"
    assert inventory["M1"]["reorder_level"] == 25


def test_set_reorder_level_zero_boundary():
    inventory = {"M1": {"name": "Paracetamol", "reorder_level": 10}}
    ok, msg = set_reorder_level(inventory, "M1", 0)
    assert ok is True
    assert msg == "Reorder level updated"
    assert inventory["M1"]["reorder_level"] == 0


def test_set_reorder_level_negative():
    inventory = {"M1": {"name": "Paracetamol", "reorder_level": 10}}
    ok, msg = set_reorder_level(inventory, "M1", -1)
    assert ok is False
    assert msg == "Reorder level cannot be negative"
    assert inventory["M1"]["reorder_level"] == 10


def test_set_reorder_level_not_found():
    inventory = {"M1": {"name": "Paracetamol", "reorder_level": 10}}
    ok, msg = set_reorder_level(inventory, "M999", 5)
    assert ok is False
    assert msg == "Medicine not found"


def test_set_reorder_level_invalid_inputs():
    with pytest.raises(TypeError):
        set_reorder_level(None, "M1", 5)
    inventory = {"M1": {"name": "Paracetamol", "reorder_level": 10}}
    with pytest.raises(TypeError):
        set_reorder_level(inventory, "M1", None)
    with pytest.raises(TypeError):
        set_reorder_level(inventory, "M1", "5")
