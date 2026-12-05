from fare import calculate_time_fare
import asyncio
import inspect


def test_calculate_time_fare_case_1():
    result = calculate_time_fare(duration_mins=10, ride_type='standard')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_time_fare_case_2():
    result = calculate_time_fare(duration_mins=0, ride_type='standard')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_time_fare_case_3():
    result = calculate_time_fare(duration_mins=1, ride_type='standard')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_time_fare_case_4():
    result = calculate_time_fare(duration_mins=100, ride_type='standard')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_time_fare_case_5():
    result = calculate_time_fare(duration_mins=-1, ride_type='standard')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'
