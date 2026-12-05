from fastapi._compat.v2 import normalize_name
import asyncio
import inspect


def test_normalize_name_case_1():
    result = normalize_name(name='Alice')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_normalize_name_case_2():
    result = normalize_name(name='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_normalize_name_case_3():
    result = normalize_name(name='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'
