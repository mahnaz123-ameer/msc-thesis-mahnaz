from fare import calculate_base_fare
import asyncio
import inspect


def test_calculate_base_fare_case_1():
    result = calculate_base_fare(ride_type='standard')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'




