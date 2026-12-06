from fastapi.param_functions import Header
import asyncio
import inspect


def test_Header_case_1():
    result = Header()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Header'


def test_Header_case_2():
    result = Header(default=[])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Header'


def test_Header_case_3():
    result = Header(default=1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Header'


def test_Header_case_4():
    result = Header(default='teststr')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Header'


def test_Header_case_5():
    result = Header(alias='p_alias')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Header'
