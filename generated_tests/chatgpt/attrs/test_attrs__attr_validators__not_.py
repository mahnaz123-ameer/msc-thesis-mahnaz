from attr.validators import not_
import asyncio
import inspect


def test_not_case_1():
    result = not_(validator='sample')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_NotValidator'


def test_not_case_2():
    result = not_(validator='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_NotValidator'


def test_not_case_3():
    result = not_(validator='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_NotValidator'


def test_not_case_4():
    result = not_(validator='sample', msg=None)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_NotValidator'


def test_not_case_5():
    result = not_(validator='sample', msg='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_NotValidator'
