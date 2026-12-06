import pytest
from driver import calculate_driver_incentive


def test_target_reached_exactly_gets_bonus():
    assert calculate_driver_incentive(50, 50, 200) == 200


def test_target_exceeded_gets_bonus():
    assert calculate_driver_incentive(80, 50, 200) == 200


def test_below_target_gets_zero():
    assert calculate_driver_incentive(49, 50, 200) == 0










def test_float_bonus_returned_unchanged():
    assert calculate_driver_incentive(20, 20, 99.5) == 99.5


def test_float_rides_and_target():
    assert calculate_driver_incentive(9.5, 10, 50) == 0
    assert calculate_driver_incentive(10.0, 10, 50) == 50


def test_negative_bonus_returned_as_is():
    assert calculate_driver_incentive(10, 5, -20) == -20


def test_negative_target_always_bonus():
    assert calculate_driver_incentive(0, -1, 30) == 30


def test_bonus_object_returned_identically():
    bonus = {"cash": 100}
    assert calculate_driver_incentive(10, 5, bonus) is bonus


def test_below_target_returns_int_zero():
    result = calculate_driver_incentive(1, 5, 99.5)
    assert result == 0 and isinstance(result, int)




def test_none_rides_raises():
    with pytest.raises(TypeError):
        calculate_driver_incentive(None, 10, 100)


def test_string_rides_raises():
    with pytest.raises(TypeError):
        calculate_driver_incentive("10", 10, 100)
