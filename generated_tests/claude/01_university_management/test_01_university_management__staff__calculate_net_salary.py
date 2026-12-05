import pytest
from staff import calculate_net_salary


def test_basic_net_salary():
    assert calculate_net_salary(50000, 5000, 2000) == 43000


def test_with_other_deductions():
    assert calculate_net_salary(50000, 5000, 2000, 1000) == 42000


def test_all_zero_deductions():
    assert calculate_net_salary(30000, 0, 0, 0) == 30000


def test_zero_gross():
    assert calculate_net_salary(0, 0, 0) == 0


def test_rounding_to_two_decimals():
    assert calculate_net_salary(1000.555, 0.001, 0) == round(1000.555 - 0.001, 2)


def test_float_values():
    assert calculate_net_salary(1000.50, 100.25, 50.10) == pytest.approx(850.15)


def test_deductions_exceed_gross_gives_negative():
    assert calculate_net_salary(1000, 800, 300) == -100


def test_negative_gross_returns_none():
    assert calculate_net_salary(-1, 0, 0) is None


def test_negative_tax_returns_none():
    assert calculate_net_salary(1000, -1, 0) is None


def test_negative_pf_returns_none():
    assert calculate_net_salary(1000, 0, -1) is None


def test_negative_other_deductions_returns_none():
    assert calculate_net_salary(1000, 0, 0, -0.01) is None


def test_none_input_raises():
    with pytest.raises(TypeError):
        calculate_net_salary(None, 0, 0)


def test_string_input_raises():
    with pytest.raises(TypeError):
        calculate_net_salary("1000", 0, 0)
