import pytest
from rich._pick import pick_bool


def test_single_true():
    assert pick_bool(True) is True


def test_single_false():
    assert pick_bool(False) is False


def test_first_non_none_true():
    assert pick_bool(None, True, False) is True


def test_first_non_none_false():
    assert pick_bool(None, False, True) is False


def test_first_value_wins():
    assert pick_bool(True, False) is True
    assert pick_bool(False, True) is False


def test_all_none_returns_false():
    assert pick_bool(None, None, None) is False


def test_single_none_returns_false():
    assert pick_bool(None) is False


def test_many_nones_then_value():
    assert pick_bool(*([None] * 50), True) is True


def test_no_values_raises():
    with pytest.raises(AssertionError):
        pick_bool()
