from delivery import estimate_delivery_days
import asyncio
import inspect


def test_estimate_delivery_days_case_1():
    result = estimate_delivery_days(zone='sample')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_estimate_delivery_days_case_2():
    result = estimate_delivery_days(zone='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_estimate_delivery_days_case_3():
    result = estimate_delivery_days(zone='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'


def test_estimate_delivery_days_case_4():
    result = estimate_delivery_days(zone='sample', is_express=True)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'int'
