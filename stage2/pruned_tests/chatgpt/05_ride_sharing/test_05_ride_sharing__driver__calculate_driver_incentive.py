from driver import calculate_driver_incentive
import asyncio
import inspect


def test_calculate_driver_incentive_case_1():
    result = calculate_driver_incentive(total_rides=10, ride_target=10, bonus_amount=1000)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_driver_incentive_case_2():
    result = calculate_driver_incentive(total_rides=0, ride_target=10, bonus_amount=1000)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_driver_incentive_case_3():
    result = calculate_driver_incentive(total_rides=1, ride_target=10, bonus_amount=1000)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_driver_incentive_case_4():
    result = calculate_driver_incentive(total_rides=100, ride_target=10, bonus_amount=1000)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_driver_incentive_case_5():
    result = calculate_driver_incentive(total_rides=-1, ride_target=10, bonus_amount=1000)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'
