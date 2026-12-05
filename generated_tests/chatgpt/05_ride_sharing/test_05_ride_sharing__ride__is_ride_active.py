from ride import is_ride_active
import asyncio
import inspect


def test_is_ride_active_case_1():
    result = is_ride_active(rides={'RID001': {'status': 'requested'}}, ride_id='RID001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_ride_active_case_2():
    result = is_ride_active(rides={}, ride_id='RID001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_ride_active_case_3():
    result = is_ride_active(rides={'RID001': {'status': 'requested'}}, ride_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_ride_active_case_4():
    result = is_ride_active(rides={'RID001': {'status': 'requested'}}, ride_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
