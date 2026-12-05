from driver import go_offline
import asyncio
import inspect


def test_go_offline_case_1():
    result = go_offline(drivers={'DRI001': {'online': False}}, driver_id='DRI001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_go_offline_case_2():
    result = go_offline(drivers={}, driver_id='DRI001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_go_offline_case_3():
    result = go_offline(drivers={'DRI001': {'online': False}}, driver_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_go_offline_case_4():
    result = go_offline(drivers={'DRI001': {'online': False}}, driver_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'
