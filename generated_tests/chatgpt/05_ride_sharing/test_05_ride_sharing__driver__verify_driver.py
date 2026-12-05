from driver import verify_driver
import asyncio
import inspect


def test_verify_driver_case_1():
    result = verify_driver(drivers={'DRI001': {'verified': True, 'active': True}}, driver_id='DRI001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_verify_driver_case_2():
    result = verify_driver(drivers={}, driver_id='DRI001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_verify_driver_case_3():
    result = verify_driver(drivers={'DRI001': {'verified': True, 'active': True}}, driver_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'


def test_verify_driver_case_4():
    result = verify_driver(drivers={'DRI001': {'verified': True, 'active': True}}, driver_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'
