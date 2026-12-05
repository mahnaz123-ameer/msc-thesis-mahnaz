from driver import is_rating_below_threshold
import asyncio
import inspect


def test_is_rating_below_threshold_case_1():
    result = is_rating_below_threshold(drivers={'DRI001': {'rating': [10, 20, 10]}}, driver_id='DRI001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_rating_below_threshold_case_2():
    result = is_rating_below_threshold(drivers={}, driver_id='DRI001')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_rating_below_threshold_case_3():
    result = is_rating_below_threshold(drivers={'DRI001': {'rating': [10, 20, 10]}}, driver_id='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_rating_below_threshold_case_4():
    result = is_rating_below_threshold(drivers={'DRI001': {'rating': [10, 20, 10]}}, driver_id='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_rating_below_threshold_case_5():
    result = is_rating_below_threshold(drivers={'DRI001': {'rating': [10, 20, 10]}}, driver_id='DRI001', threshold=75)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
