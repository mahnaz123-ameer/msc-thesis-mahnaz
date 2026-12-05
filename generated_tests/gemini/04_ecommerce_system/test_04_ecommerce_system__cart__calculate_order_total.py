import pytest

from cart import calculate_order_total


def test_normal_defaults():
    assert calculate_order_total(100, 10) == 110


def test_normal_with_vat_and_discount():
    assert calculate_order_total(100, 10, vat=20, discount=15) == 115


def test_normal_positional_floats():
    assert calculate_order_total(49.99, 5.50, 8.25, 10.00) == 53.74


def test_normal_float_precision_rounding():
    assert calculate_order_total(0.1, 0.2) == 0.3


def test_normal_rounds_to_two_decimal_places():
    assert calculate_order_total(10.126, 0.001, vat=0.001, discount=0.002) == 10.13
    assert calculate_order_total(10.121, 0.001, vat=0.001, discount=0.001) == 10.12


def test_edge_all_zeros():
    assert calculate_order_total(0, 0, 0, 0) == 0


def test_edge_zero_subtotal_with_shipping():
    assert calculate_order_total(0, 5.99) == 5.99


def test_edge_free_shipping():
    assert calculate_order_total(75.50, 0, vat=7.55) == 83.05


def test_edge_discount_equals_total():
    assert calculate_order_total(50, 10, vat=5, discount=65) == 0


def test_edge_discount_exceeds_total():
    assert calculate_order_total(50, 10, vat=0, discount=100) == -40


def test_edge_large_values():
    assert calculate_order_total(1_000_000.12, 500.34, vat=100_000.56, discount=50.02) == 1_100_451.0


def test_edge_small_values_round_to_zero():
    assert calculate_order_total(0.001, 0.001) == 0.0


def test_invalid_negative_subtotal():
    assert calculate_order_total(-0.01, 10) is None


def test_invalid_negative_shipping():
    assert calculate_order_total(100, -5) is None


def test_invalid_negative_vat():
    assert calculate_order_total(100, 10, vat=-1) is None


def test_invalid_negative_discount():
    assert calculate_order_total(100, 10, discount=-2.5) is None


def test_invalid_all_negative():
    assert calculate_order_total(-10, -5, -2, -1) is None


def test_invalid_string_input_raises_type_error():
    with pytest.raises(TypeError):
        calculate_order_total("100", 10)


def test_invalid_none_input_raises_type_error():
    with pytest.raises(TypeError):
        calculate_order_total(100, None)


def test_invalid_vat_type_raises_type_error():
    with pytest.raises(TypeError):
        calculate_order_total(100, 10, vat="5")


def test_invalid_discount_type_raises_type_error():
    with pytest.raises(TypeError):
        calculate_order_total(100, 10, discount=None)
