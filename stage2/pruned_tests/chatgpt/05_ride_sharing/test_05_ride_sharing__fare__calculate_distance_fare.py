from fare import calculate_distance_fare
import asyncio
import inspect


def test_calculate_distance_fare_case_1():
    result = calculate_distance_fare(distance_km=12.5, ride_type='standard')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'float'


def test_calculate_distance_fare_case_2():
    result = calculate_distance_fare(distance_km=0, ride_type='standard')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_calculate_distance_fare_case_3():
    result = calculate_distance_fare(distance_km=1, ride_type='standard')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_distance_fare_case_4():
    result = calculate_distance_fare(distance_km=10, ride_type='standard')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_calculate_distance_fare_case_5():
    result = calculate_distance_fare(distance_km=100, ride_type='standard')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'
