import pytest
from cart import calculate_order_total


def test_basic_total():
    assert calculate_order_total(100, 20) == 120


def test_with_vat_and_discount():
    assert calculate_order_total(100, 20, vat=15, discount=10) == 125


def test_all_zero():
    assert calculate_order_total(0, 0, 0, 0) == 0


def test_rounding():
    assert calculate_order_total(10.005, 0.001) == round(10.006, 2)
    assert calculate_order_total(0.1, 0.2) == 0.3


def test_float_values():
    assert calculate_order_total(99.99, 5.01, vat=1.5, discount=0.5) == 106.0


def test_discount_larger_than_total_gives_negative():
    assert calculate_order_total(10, 0, discount=50) == -40


@pytest.mark.parametrize("args", [
    (-1, 0, 0, 0),
    (0, -1, 0, 0),
    (0, 0, -1, 0),
    (0, 0, 0, -1),
    (-0.01, 10, 0, 0),
])
def test_negative_inputs_return_none(args):
    assert calculate_order_total(*args) is None


def test_defaults_are_zero():
    assert calculate_order_total(50, 10) == calculate_order_total(50, 10, 0, 0)


def test_large_values():
    assert calculate_order_total(10**9, 10**6) == 10**9 + 10**6


def test_none_raises():
    with pytest.raises(TypeError):
        calculate_order_total(None, 10)


def test_string_raises():
    with pytest.raises(TypeError):
        calculate_order_total("100", 10)
