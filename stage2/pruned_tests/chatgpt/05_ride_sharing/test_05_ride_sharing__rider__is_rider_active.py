from rider import is_rider_active
import asyncio
import inspect


def test_is_rider_active_case_1():
    result = is_rider_active(riders={'RID001': {'active': 'sample'}}, rider_id='RID001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_is_rider_active_case_2():
    result = is_rider_active(riders={}, rider_id='RID001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_rider_active_case_3():
    result = is_rider_active(riders={'RID001': {'active': 'sample'}}, rider_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_rider_active_case_4():
    result = is_rider_active(riders={'RID001': {'active': 'sample'}}, rider_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
