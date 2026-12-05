import pytest
from medicine import is_stock_low


@pytest.fixture
def inventory():
    return {
        "M1": {"name": "Paracetamol", "stock": 100, "reorder_level": 20},
        "M2": {"name": "Insulin", "stock": 5, "reorder_level": 10},
        "M3": {"name": "Aspirin", "stock": 20, "reorder_level": 20},
        "M4": {"name": "Morphine", "stock": 0, "reorder_level": 0},
    }


def test_stock_above_reorder_level_is_not_low(inventory):
    assert is_stock_low(inventory, "M1") is False


def test_stock_below_reorder_level_is_low(inventory):
    assert is_stock_low(inventory, "M2") is True


def test_stock_equal_to_reorder_level_is_low(inventory):
    assert is_stock_low(inventory, "M3") is True


def test_zero_stock_zero_reorder_level_is_low(inventory):
    assert is_stock_low(inventory, "M4") is True


def test_one_above_reorder_level_is_not_low():
    inventory = {"M1": {"stock": 21, "reorder_level": 20}}
    assert is_stock_low(inventory, "M1") is False


def test_zero_stock_is_low():
    inventory = {"M1": {"stock": 0, "reorder_level": 5}}
    assert is_stock_low(inventory, "M1") is True


def test_unknown_medicine_returns_false(inventory):
    assert is_stock_low(inventory, "M99") is False


def test_empty_inventory_returns_false():
    assert is_stock_low({}, "M1") is False


def test_none_id_returns_false(inventory):
    assert is_stock_low(inventory, None) is False


def test_float_values():
    inventory = {"M1": {"stock": 9.5, "reorder_level": 10.0}}
    assert is_stock_low(inventory, "M1") is True


def test_does_not_modify_inventory(inventory):
    before = {k: dict(v) for k, v in inventory.items()}
    is_stock_low(inventory, "M2")
    assert inventory == before


def test_missing_reorder_level_raises_key_error():
    with pytest.raises(KeyError):
        is_stock_low({"M1": {"stock": 5}}, "M1")


def test_none_stock_raises_type_error():
    with pytest.raises(TypeError):
        is_stock_low({"M1": {"stock": None, "reorder_level": 5}}, "M1")
