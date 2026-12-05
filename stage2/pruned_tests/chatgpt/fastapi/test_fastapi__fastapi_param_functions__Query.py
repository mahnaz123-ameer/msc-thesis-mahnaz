from fastapi.param_functions import Query
import asyncio
import inspect


def test_Query_case_1():
    result = Query()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Query'


def test_Query_case_2():
    result = Query(default=None)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Query'


def test_Query_case_3():
    result = Query(default=1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Query'


def test_Query_case_4():
    result = Query(default='teststr')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Query'


def test_Query_case_5():
    result = Query(alias=None)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Query'
