import pytest
from mobile_banking import calculate_send_money_fee


@pytest.mark.parametrize("amount,fee", [
    (1, 5), (500, 5), (1000, 5),
    (1000.01, 10), (1001, 10), (5000, 10),
    (5001, 15), (10000, 15),
    (10001, 20), (1_000_000, 20),
])
def test_fee_tiers(amount, fee):
    assert calculate_send_money_fee(amount) == fee


def test_small_fractional_amount():
    assert calculate_send_money_fee(0.01) == 5


def test_zero_amount_returns_none():
    assert calculate_send_money_fee(0) is None


def test_negative_amount_returns_none():
    assert calculate_send_money_fee(-100) is None


def test_fee_non_decreasing():
    fees = [calculate_send_money_fee(a) for a in (10, 2000, 7000, 20000)]
    assert fees == sorted(fees)


def test_none_raises():
    with pytest.raises(TypeError):
        calculate_send_money_fee(None)


def test_string_raises():
    with pytest.raises(TypeError):
        calculate_send_money_fee("100")
