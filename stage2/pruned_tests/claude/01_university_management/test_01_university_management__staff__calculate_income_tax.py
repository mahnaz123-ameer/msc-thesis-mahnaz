import pytest
from staff import calculate_income_tax


def test_zero_salary_no_tax():
    assert calculate_income_tax(0) == 0


def test_below_threshold_no_tax():
    assert calculate_income_tax(20000) == 0


def test_exactly_threshold_no_tax():
    assert calculate_income_tax(25000) == 0


def test_second_bracket():
    # annual 360000 -> 60000 * 5% = 3000 / 12
    assert calculate_income_tax(30000) == 250.0


def test_second_bracket_just_above_threshold():
    # annual 300012 -> 12 * 0.05 / 12 = 0.05
    assert calculate_income_tax(25001) == pytest.approx(0.05)


def test_third_bracket():
    # annual 600000 -> 5000 + 200000*0.10 = 25000 / 12
    assert calculate_income_tax(50000) == pytest.approx(2083.33)


def test_third_bracket_upper_boundary():
    # annual 700000 -> 5000 + 30000 = 35000 / 12
    assert calculate_income_tax(700000 / 12) == pytest.approx(2916.67)


def test_top_bracket():
    # annual 1,200,000 -> 5000 + 30000 + 500000*0.15 = 110000 / 12
    assert calculate_income_tax(100000) == pytest.approx(9166.67)


def test_result_rounded_to_two_decimals():
    result = calculate_income_tax(50000)
    assert round(result, 2) == result


def test_tax_monotonic_increasing():
    values = [calculate_income_tax(s) for s in (20000, 30000, 40000, 60000, 100000)]
    assert values == sorted(values)


def test_negative_salary_returns_none():
    assert calculate_income_tax(-1) is None


def test_large_negative_returns_none():
    assert calculate_income_tax(-100000) is None


def test_none_raises():
    with pytest.raises(TypeError):
        calculate_income_tax(None)


def test_string_raises():
    with pytest.raises(TypeError):
        calculate_income_tax("50000")
