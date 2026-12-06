from fare import is_minimum_fare_met
import asyncio
import inspect


def test_is_minimum_fare_met_case_1():
    result = is_minimum_fare_met(fare=120, ride_type='standard')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'








