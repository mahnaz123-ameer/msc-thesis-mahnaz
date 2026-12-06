import pytest
from rich._pick import pick_bool


def test_pick_bool_first_non_none():
    assert pick_bool(True, False) is True
    assert pick_bool(False, True) is False
    assert pick_bool(None, True, False) is True
    assert pick_bool(None, None, False) is False


def test_pick_bool_all_none():
    assert pick_bool(None) is False
    assert pick_bool(None, None, None) is False


def test_pick_bool_single_value():
    assert pick_bool(True) is True
    assert pick_bool(False) is False


def test_pick_bool_no_values_raises():
    with pytest.raises(AssertionError):
        pick_bool()
