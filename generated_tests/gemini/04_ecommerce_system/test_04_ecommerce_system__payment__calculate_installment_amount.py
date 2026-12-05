import pytest
from payment import calculate_installment_amount


def test_zero_interest_default_even_division():
    assert calculate_installment_amount(1200, 12) == 100.0


def test_zero_interest_explicit_even_division():
    assert calculate_installment_amount(1000, 4, 0) == 250.0


def test_zero_interest_float_zero():
    assert calculate_installment_amount(1000, 4, 0.0) == 250.0


def test_zero_interest_rounds_down():
    assert calculate_installment_amount(100, 3) == 33.33


def test_zero_interest_rounds_up():
    assert calculate_installment_amount(100, 6) == 16.67


def test_zero_interest_float_total():
    assert calculate_installment_amount(999.99, 3) == 333.33


def test_single_installment_zero_interest():
    assert calculate_installment_amount(500, 1) == 500.0


def test_with_interest_standard_emi():
    assert calculate_installment_amount(12000, 12, 12) == 1066.19


def test_single_installment_with_interest():
    assert calculate_installment_amount(1000, 1, 12) == 1010.0


def test_with_high_interest_rate():
    assert calculate_installment_amount(1000, 2, 120) == 576.19


def test_with_fractional_interest_rate():
    result = calculate_installment_amount(5000, 6, 8.5)
    assert result == 853.97


def test_very_small_positive_total():
    assert calculate_installment_amount(0.01, 1) == 0.01


def test_very_small_total_rounds_to_zero():
    assert calculate_installment_amount(0.01, 3) == 0.0


def test_large_total_and_long_tenure():
    result = calculate_installment_amount(1_000_000, 360, 6)
    assert isinstance(result, float)
    assert result == 5995.51


def test_very_small_interest_rate():
    result = calculate_installment_amount(10000, 12, 0.01)
    assert result >= round(10000 / 12, 2)


def test_zero_total_returns_none():
    assert calculate_installment_amount(0, 12) is None
    assert calculate_installment_amount(0, 12, 10) is None


def test_negative_total_returns_none():
    assert calculate_installment_amount(-500, 6) is None
    assert calculate_installment_amount(-500, 6, 5) is None


def test_zero_installments_returns_none():
    assert calculate_installment_amount(1000, 0) is None
    assert calculate_installment_amount(1000, 0, 10) is None


def test_negative_installments_returns_none():
    assert calculate_installment_amount(1000, -3) is None
    assert calculate_installment_amount(1000, -3, 10) is None


def test_both_total_and_installments_invalid_returns_none():
    assert calculate_installment_amount(0, 0) is None
    assert calculate_installment_amount(-100, -5) is None


def test_invalid_types_raise_type_error():
    with pytest.raises(TypeError):
        calculate_installment_amount(None, 12)
    with pytest.raises(TypeError):
        calculate_installment_amount(1000, None)
    with pytest.raises(TypeError):
        calculate_installment_amount("1000", 12)
    with pytest.raises(TypeError):
        calculate_installment_amount(1000, 12, "5")
