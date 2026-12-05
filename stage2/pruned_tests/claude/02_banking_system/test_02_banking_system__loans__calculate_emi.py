import pytest
from loans import calculate_emi


def test_standard_emi():
    assert calculate_emi(100000, 12, 12) == pytest.approx(8884.88, abs=0.01)


def test_emi_matches_formula():
    p, annual, n = 500000, 9, 240
    r = annual / 100 / 12
    expected = p * r * (1 + r) ** n / ((1 + r) ** n - 1)
    assert calculate_emi(p, annual, n) == pytest.approx(round(expected, 2), abs=0.01)


def test_zero_rate_divides_evenly():
    assert calculate_emi(12000, 0, 12) == 1000.0


def test_zero_rate_rounding():
    assert calculate_emi(10000, 0, 3) == 3333.33


def test_single_month_tenure():
    # one month: principal plus one month's interest
    assert calculate_emi(1200, 12, 1) == pytest.approx(1212.0)


def test_emi_times_tenure_exceeds_principal():
    assert calculate_emi(100000, 10, 24) * 24 > 100000


def test_higher_rate_gives_higher_emi():
    assert calculate_emi(100000, 15, 36) > calculate_emi(100000, 10, 36)


def test_longer_tenure_gives_lower_emi():
    assert calculate_emi(100000, 10, 60) < calculate_emi(100000, 10, 12)


def test_zero_principal_returns_none():
    assert calculate_emi(0, 10, 12) is None


def test_negative_principal_returns_none():
    assert calculate_emi(-1000, 10, 12) is None


def test_zero_tenure_returns_none():
    assert calculate_emi(1000, 10, 0) is None


def test_negative_tenure_returns_none():
    assert calculate_emi(1000, 10, -6) is None


def test_none_principal_raises():
    with pytest.raises(TypeError):
        calculate_emi(None, 10, 12)


def test_string_rate_raises():
    with pytest.raises(TypeError):
        calculate_emi(1000, "10", 12)
