from cards import calculate_minimum_payment
import pytest


def test_calculate_minimum_payment_zero_balance():
    assert calculate_minimum_payment(0) == 0


def test_calculate_minimum_payment_negative_balance():
    assert calculate_minimum_payment(-100) == 0


def test_calculate_minimum_payment_below_minimum_amount():
    # 5% of 4000 is 200, which is less than default min_amount 500
    assert calculate_minimum_payment(4000) == 500


def test_calculate_minimum_payment_above_minimum_amount():
    # 5% of 20000 is 1000, which is greater than default min_amount 500
    assert calculate_minimum_payment(20000) == 1000






def test_calculate_minimum_payment_custom_percent_exceeds_amount():
    # 20% of 2000 is 400, which exceeds custom min_amount 300
    assert calculate_minimum_payment(2000, min_percent=20, min_amount=300) == 400


