import pytest

from fees import calculate_tuition_fee


def test_default_fee_for_typical_credit_hours():
    assert calculate_tuition_fee(3) == 15000


def test_zero_credit_hours_returns_zero():
    assert calculate_tuition_fee(0) == 0


def test_custom_fee_per_credit():
    assert calculate_tuition_fee(6, 7500) == 45000


def test_custom_fee_using_keyword_arguments():
    assert calculate_tuition_fee(credit_hours=4, fee_per_credit=1250) == 5000


def test_negative_credit_hours_returns_none():
    assert calculate_tuition_fee(-1) is None


def test_negative_credit_hours_with_custom_fee_returns_none():
    assert calculate_tuition_fee(-5, 1000) is None


def test_float_credit_hours():
    assert calculate_tuition_fee(2.5) == pytest.approx(12500)


def test_float_fee_per_credit():
    assert calculate_tuition_fee(3, 1000.5) == pytest.approx(3001.5)


def test_zero_fee_per_credit():
    assert calculate_tuition_fee(12, 0) == 0


def test_large_credit_hours_and_fee():
    assert calculate_tuition_fee(1000, 5000) == 5_000_000


@pytest.mark.parametrize("invalid_credit_hours", [None, "3", [3], {}])
def test_invalid_credit_hours_type_raises_type_error(invalid_credit_hours):
    with pytest.raises(TypeError):
        calculate_tuition_fee(invalid_credit_hours)


def test_complex_credit_hours_raises_type_error():
    with pytest.raises(TypeError):
        calculate_tuition_fee(1 + 2j)


def test_none_fee_per_credit_raises_type_error():
    with pytest.raises(TypeError):
        calculate_tuition_fee(1, None)
