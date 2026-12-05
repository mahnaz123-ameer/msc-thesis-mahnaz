from httpx._utils import to_str
import asyncio
import inspect


def test_to_str_case_1():
    result = to_str(value='hello')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_to_str_case_2():
    result = to_str(value='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_to_str_case_3():
    result = to_str(value='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_to_str_case_4():
    result = to_str(value='hello', encoding='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_to_str_case_5():
    result = to_str(value='hello', encoding='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'
