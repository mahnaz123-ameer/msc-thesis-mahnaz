from fastapi.param_functions import Cookie
import asyncio
import inspect


def test_Cookie_case_1():
    result = Cookie()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Cookie'


def test_Cookie_case_2():
    result = Cookie(default=[])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Cookie'


def test_Cookie_case_3():
    result = Cookie(default=1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Cookie'


def test_Cookie_case_4():
    result = Cookie(default='teststr')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Cookie'


def test_Cookie_case_5():
    result = Cookie(alias='p_alias')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Cookie'
