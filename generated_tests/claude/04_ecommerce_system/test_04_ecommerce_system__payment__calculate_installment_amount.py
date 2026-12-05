import pytest
from payment import calculate_installment_amount


def expected_emi(total, n, rate):
    r = rate / 100 / 12
    return round(total * r / (1 - (1 + r) ** (-n)), 2)


def test_zero_interest_equal_split():
    assert calculate_installment_amount(1200, 12) == 100.0


def test_zero_interest_rounding():
    assert calculate_installment_amount(100, 3) == 33.33


def test_explicit_zero_interest():
    assert calculate_installment_amount(1000, 4, interest_rate=0) == 250.0


def test_with_interest_known_value():
    assert calculate_installment_amount(12000, 12, interest_rate=12) == 1066.18


def test_with_interest_matches_formula():
    assert calculate_installment_amount(50000, 6, interest_rate=9) == expected_emi(50000, 6, 9)


def test_interest_increases_installment():
    no_interest = calculate_installment_amount(10000, 10)
    with_interest = calculate_installment_amount(10000, 10, interest_rate=15)
    assert with_interest > no_interest


def test_single_installment_zero_interest():
    assert calculate_installment_amount(999.99, 1) == 999.99


def test_single_installment_with_interest():
    # One month: total * (1 + r)
    assert calculate_installment_amount(1200, 1, interest_rate=12) == 1212.0


def test_zero_total_returns_none():
    assert calculate_installment_amount(0, 12) is None


def test_negative_total_returns_none():
    assert calculate_installment_amount(-100, 12) is None


def test_zero_installments_returns_none():
    assert calculate_installment_amount(1000, 0) is None


def test_negative_installments_returns_none():
    assert calculate_installment_amount(1000, -3, interest_rate=10) is None


def test_non_numeric_total_raises():
    with pytest.raises(TypeError):
        calculate_installment_amount("1000", 12)
