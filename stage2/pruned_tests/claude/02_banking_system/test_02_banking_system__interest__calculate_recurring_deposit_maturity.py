import pytest
from interest import calculate_recurring_deposit_maturity


def test_one_month():
    # 1000 * ((1.01 - 1) / 0.01) * 1.01 = 1010
    assert calculate_recurring_deposit_maturity(1000, 12, 1) == pytest.approx(1010.0)


def test_two_months():
    # 1000 * 2.01 * 1.01 = 2030.1
    assert calculate_recurring_deposit_maturity(1000, 12, 2) == pytest.approx(2030.1)


def test_twelve_months_exceeds_total_deposits():
    result = calculate_recurring_deposit_maturity(1000, 6, 12)
    assert result > 12000
    expected = 1000 * (((1 + 0.005) ** 12 - 1) / 0.005) * 1.005
    assert result == pytest.approx(round(expected, 2), abs=0.01)


def test_higher_rate_gives_higher_maturity():
    assert calculate_recurring_deposit_maturity(500, 8, 24) > calculate_recurring_deposit_maturity(500, 6, 24)


def test_result_rounded():
    result = calculate_recurring_deposit_maturity(333, 7.5, 7)
    assert result == round(result, 2)


def test_zero_deposit_returns_none():
    assert calculate_recurring_deposit_maturity(0, 12, 12) is None


def test_negative_deposit_returns_none():
    assert calculate_recurring_deposit_maturity(-100, 12, 12) is None


def test_zero_rate_returns_none():
    assert calculate_recurring_deposit_maturity(1000, 0, 12) is None


def test_negative_rate_returns_none():
    assert calculate_recurring_deposit_maturity(1000, -1, 12) is None


def test_zero_months_returns_none():
    assert calculate_recurring_deposit_maturity(1000, 12, 0) is None


def test_negative_months_returns_none():
    assert calculate_recurring_deposit_maturity(1000, 12, -3) is None


def test_none_input_raises():
    with pytest.raises(TypeError):
        calculate_recurring_deposit_maturity(None, 12, 12)
