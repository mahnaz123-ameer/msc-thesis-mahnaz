import pytest
from medicine import get_low_stock_medicines


def _inv():
    return {
        "M1": {"stock": 10, "reorder_level": 50},
        "M2": {"stock": 100, "reorder_level": 50},
        "M3": {"stock": 50, "reorder_level": 50},
        "M4": {"stock": 0, "reorder_level": 0},
    }


def test_low_stock_returned():
    assert set(get_low_stock_medicines(_inv())) == {"M1", "M3", "M4"}


def test_stock_equal_reorder_level_is_low():
    assert "M3" in get_low_stock_medicines(_inv())


def test_stock_above_reorder_not_low():
    assert "M2" not in get_low_stock_medicines(_inv())


def test_zero_stock_zero_reorder_is_low():
    assert "M4" in get_low_stock_medicines(_inv())


def test_empty_inventory():
    assert get_low_stock_medicines({}) == {}


def test_none_low():
    inv = {"M1": {"stock": 60, "reorder_level": 50}}
    assert get_low_stock_medicines(inv) == {}


def test_returned_values_are_original():
    inv = _inv()
    assert get_low_stock_medicines(inv)["M1"] is inv["M1"]


def test_negative_stock_is_low():
    assert "M1" in get_low_stock_medicines({"M1": {"stock": -5, "reorder_level": 0}})


def test_missing_reorder_level_raises():
    with pytest.raises(KeyError):
        get_low_stock_medicines({"M1": {"stock": 5}})


def test_missing_stock_raises():
    with pytest.raises(KeyError):
        get_low_stock_medicines({"M1": {"reorder_level": 5}})
