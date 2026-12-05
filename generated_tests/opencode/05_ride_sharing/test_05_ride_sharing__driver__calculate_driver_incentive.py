from driver import calculate_driver_incentive

import pytest


def test_below_target_returns_zero():
    assert calculate_driver_incentive(total_rides=5, ride_target=10, bonus_amount=100) == 0


def test_at_target_returns_bonus():
    assert calculate_driver_incentive(total_rides=10, ride_target=10, bonus_amount=100) == 100


def test_above_target_returns_bonus():
    assert calculate_driver_incentive(total_rides=15, ride_target=10, bonus_amount=100) == 100


def test_zero_rides_below_nonzero_target_returns_zero():
    assert calculate_driver_incentive(total_rides=0, ride_target=5, bonus_amount=50) == 0


def test_zero_target_returns_bonus_when_rides_non_negative():
    assert calculate_driver_incentive(total_rides=0, ride_target=0, bonus_amount=75) == 75


def test_zero_bonus_amount_returns_zero_bonus():
    assert calculate_driver_incentive(total_rides=10, ride_target=10, bonus_amount=0) == 0


def test_large_numbers():
    assert (
        calculate_driver_incentive(total_rides=1_000_000, ride_target=1_000_000, bonus_amount=500_000)
        == 500_000
    )


def test_negative_total_rides_below_target_returns_zero():
    assert calculate_driver_incentive(total_rides=-1, ride_target=10, bonus_amount=100) == 0


def test_negative_target_returns_bonus_for_non_negative_rides():
    assert calculate_driver_incentive(total_rides=0, ride_target=-5, bonus_amount=100) == 100


def test_float_values_at_target():
    assert calculate_driver_incentive(total_rides=10.0, ride_target=10.0, bonus_amount=99.5) == 99.5


def test_float_values_below_target():
    assert calculate_driver_incentive(total_rides=9.9, ride_target=10.0, bonus_amount=100.0) == 0


def test_invalid_total_rides_type_raises_type_error():
    with pytest.raises(TypeError):
        calculate_driver_incentive(total_rides="10", ride_target=5, bonus_amount=100)


def test_invalid_ride_target_type_raises_type_error():
    with pytest.raises(TypeError):
        calculate_driver_incentive(total_rides=10, ride_target=None, bonus_amount=100)


def test_missing_arguments_raises_type_error():
    with pytest.raises(TypeError):
        calculate_driver_incentive(10, 5)
