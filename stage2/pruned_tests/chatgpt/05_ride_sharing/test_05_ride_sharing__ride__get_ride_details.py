from ride import get_ride_details
import asyncio
import inspect


def test_get_ride_details_case_1():
    result = get_ride_details(rides={}, ride_id='RID001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_get_ride_details_case_2():
    result = get_ride_details(rides={'__sample__': 1}, ride_id='RID001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_get_ride_details_case_3():
    result = get_ride_details(rides={}, ride_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_get_ride_details_case_4():
    result = get_ride_details(rides={}, ride_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'
