from httpx._urlparse import PERCENT
import asyncio
import inspect


def test_PERCENT_case_1():
    result = PERCENT(string='hello world')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_PERCENT_case_2():
    result = PERCENT(string='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_PERCENT_case_3():
    result = PERCENT(string='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'
