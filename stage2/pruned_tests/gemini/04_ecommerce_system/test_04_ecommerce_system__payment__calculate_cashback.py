import pytest
from payment import calculate_cashback


def test_normal_cashback_below_cap():
    assert calculate_cashback(500, 5) == 25.0


def test_normal_cashback_with_floats_and_rounding():
    assert calculate_cashback(123.45, 2.5) == 3.09
    assert calculate_cashback(33.33, 10) == 3.33


def test_cashback_capped_at_default_max():
    assert calculate_cashback(5000, 10) == 100


def test_cashback_capped_at_custom_max():
    assert calculate_cashback(1000, 10, max_cashback=50) == 50


def test_cashback_below_custom_max():
    assert calculate_cashback(200, 10, max_cashback=500) == 20.0


def test_cashback_exact_boundary_at_max():
    assert calculate_cashback(1000, 10, max_cashback=100) == 100.0


def test_zero_amount_returns_zero():
    assert calculate_cashback(0, 10) == 0


def test_negative_amount_returns_zero():
    assert calculate_cashback(-100, 10) == 0


def test_zero_cashback_percent_returns_zero():
    assert calculate_cashback(500, 0) == 0


def test_negative_cashback_percent_returns_zero():
    assert calculate_cashback(500, -5) == 0


def test_both_amount_and_percent_non_positive_returns_zero():
    assert calculate_cashback(-50, -10) == 0
    assert calculate_cashback(0, 0) == 0


def test_zero_max_cashback_returns_zero():
    assert calculate_cashback(500, 10, max_cashback=0) == 0


def test_negative_max_cashback():
    assert calculate_cashback(500, 10, max_cashback=-10) == -10


def test_very_small_cashback_rounds_to_zero():
    assert calculate_cashback(0.01, 1) == 0.0


def test_cashback_percent_over_100():
    assert calculate_cashback(50, 200, max_cashback=200) == 100.0


def test_large_amount_capped():
    assert calculate_cashback(1_000_000, 5, max_cashback=1000) == 1000


@pytest.mark.parametrize("invalid_amount", [None, "100", [100], {"amount": 100}])
def test_invalid_amount_type_raises_type_error(invalid_amount):
    with pytest.raises(TypeError):
        calculate_cashback(invalid_amount, 10)


@pytest.mark.parametrize("invalid_percent", [None, "10", [10], {"percent": 10}])
def test_invalid_percent_type_raises_type_error(invalid_percent):
    with pytest.raises(TypeError):
        calculate_cashback(100, invalid_percent)


@pytest.mark.parametrize("invalid_max", [None, "50", [50], {"max": 50}])
def test_invalid_max_cashback_type_raises_type_error(invalid_max):
    with pytest.raises(TypeError):
        calculate_cashback(100, 10, max_cashback=invalid_max)
