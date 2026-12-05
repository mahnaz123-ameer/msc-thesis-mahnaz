from rider import deactivate_rider
import asyncio
import inspect


def test_deactivate_rider_case_1():
    result = deactivate_rider(riders={'RID001': {'active': False}}, rider_id='RID001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_deactivate_rider_case_2():
    result = deactivate_rider(riders={}, rider_id='RID001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_deactivate_rider_case_3():
    result = deactivate_rider(riders={'RID001': {'active': False}}, rider_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_deactivate_rider_case_4():
    result = deactivate_rider(riders={'RID001': {'active': False}}, rider_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'
