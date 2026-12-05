import pytest
from fare import calculate_toll_adjustment


def test_adds_toll():
    assert calculate_toll_adjustment(20, 5) == 25


def test_rounding():
    assert calculate_toll_adjustment(10.111, 2.222) == 12.33


def test_zero_toll():
    assert calculate_toll_adjustment(15.5, 0) == 15.5


def test_zero_base():
    assert calculate_toll_adjustment(0, 3.75) == 3.75


def test_both_zero():
    assert calculate_toll_adjustment(0, 0) == 0


def test_negative_base_returns_none():
    assert calculate_toll_adjustment(-1, 5) is None


def test_negative_toll_returns_none():
    assert calculate_toll_adjustment(10, -0.01) is None


def test_both_negative_returns_none():
    assert calculate_toll_adjustment(-1, -1) is None


def test_float_precision():
    assert calculate_toll_adjustment(0.1, 0.2) == 0.3


def test_large_values():
    assert calculate_toll_adjustment(1_000_000, 0.5) == 1_000_000.5


def test_none_raises():
    with pytest.raises(TypeError):
        calculate_toll_adjustment(None, 5)


def test_string_raises():
    with pytest.raises(TypeError):
        calculate_toll_adjustment(10, "5")
