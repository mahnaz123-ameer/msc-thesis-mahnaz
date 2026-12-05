import pytest
from staff import calculate_gross_salary


def test_default_allowances():
    # 10000 + 30% (3000) + 10% (1000) + 2000 transport
    assert calculate_gross_salary(10000) == 16000.0


def test_another_default_case():
    # 50000 + 15000 + 5000 + 2000
    assert calculate_gross_salary(50000) == 72000.0


def test_custom_house_allowance():
    # 10000 + 5000 + 1000 + 2000
    assert calculate_gross_salary(10000, house_allowance_pct=50) == 18000.0


def test_custom_medical_allowance():
    # 10000 + 3000 + 2000 + 2000
    assert calculate_gross_salary(10000, medical_allowance_pct=20) == 17000.0


def test_custom_transport_allowance():
    assert calculate_gross_salary(10000, transport_allowance=5000) == 19000.0


def test_zero_allowances():
    assert calculate_gross_salary(
        10000, house_allowance_pct=0, medical_allowance_pct=0, transport_allowance=0
    ) == 10000


def test_rounding_to_two_decimals():
    # 1234.567 * 1.4 + 2000 = 3728.3938 -> 3728.39
    assert calculate_gross_salary(1234.567) == 3728.39


def test_small_positive_salary():
    assert calculate_gross_salary(1) == 2001.4


def test_zero_salary_returns_none():
    assert calculate_gross_salary(0) is None


def test_negative_salary_returns_none():
    assert calculate_gross_salary(-5000) is None


def test_none_salary_raises():
    with pytest.raises(TypeError):
        calculate_gross_salary(None)


def test_string_salary_raises():
    with pytest.raises(TypeError):
        calculate_gross_salary("10000")
