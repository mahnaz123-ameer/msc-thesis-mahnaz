from fare import is_minimum_fare_met
import asyncio
import inspect


def test_is_minimum_fare_met_case_1():
    result = is_minimum_fare_met(fare=120, ride_type='standard')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_minimum_fare_met_case_2():
    result = is_minimum_fare_met(fare=0, ride_type='standard')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_minimum_fare_met_case_3():
    result = is_minimum_fare_met(fare=1, ride_type='standard')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_minimum_fare_met_case_4():
    result = is_minimum_fare_met(fare=10, ride_type='standard')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_minimum_fare_met_case_5():
    result = is_minimum_fare_met(fare=100, ride_type='standard')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
