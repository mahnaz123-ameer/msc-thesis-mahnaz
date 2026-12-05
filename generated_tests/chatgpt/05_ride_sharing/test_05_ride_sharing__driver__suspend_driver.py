from driver import suspend_driver
import asyncio
import inspect


def test_suspend_driver_case_1():
    result = suspend_driver(drivers={'DRI001': {'active': False, 'online': False, 'suspension_reason': ''}}, driver_id='DRI001', reason='Requested by user')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_suspend_driver_case_2():
    result = suspend_driver(drivers={}, driver_id='DRI001', reason='Requested by user')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_suspend_driver_case_3():
    result = suspend_driver(drivers={'DRI001': {'active': False, 'online': False, 'suspension_reason': ''}}, driver_id='', reason='Requested by user')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_suspend_driver_case_4():
    result = suspend_driver(drivers={'DRI001': {'active': False, 'online': False, 'suspension_reason': ''}}, driver_id='__missing__', reason='Requested by user')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_suspend_driver_case_5():
    result = suspend_driver(drivers={'DRI001': {'active': False, 'online': False, 'suspension_reason': ''}}, driver_id='DRI001', reason='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'
