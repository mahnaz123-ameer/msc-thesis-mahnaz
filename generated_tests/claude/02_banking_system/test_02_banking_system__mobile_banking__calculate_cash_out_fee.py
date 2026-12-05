import pytest

from mobile_banking import calculate_cash_out_fee


def test_fee_on_1000():
    assert calculate_cash_out_fee(1000) == 18.5


def test_fee_on_100():
    assert calculate_cash_out_fee(100) == 1.85


def test_fee_on_large_amount():
    assert calculate_cash_out_fee(1_000_000) == 18500.0


def test_fee_on_float_amount():
    assert calculate_cash_out_fee(2500.75) == pytest.approx(46.26, abs=0.01)


def test_result_rounded_to_two_decimals():
    result = calculate_cash_out_fee(1234.56)
    assert result == round(result, 2)


def test_tiny_amount_rounds_to_zero():
    assert calculate_cash_out_fee(0.1) == 0.0


def test_zero_amount_returns_none():
    assert calculate_cash_out_fee(0) is None


def test_negative_amount_returns_none():
    assert calculate_cash_out_fee(-100) is None


def test_none_amount_raises_type_error():
    with pytest.raises(TypeError):
        calculate_cash_out_fee(None)


def test_string_amount_raises_type_error():
    with pytest.raises(TypeError):
        calculate_cash_out_fee("1000")
