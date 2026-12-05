from requests._internal_utils import to_native_string
import asyncio
import inspect


def test_to_native_string_case_1():
    result = to_native_string(string='T')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_to_native_string_case_2():
    result = to_native_string(string='hello world')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_to_native_string_case_3():
    result = to_native_string(string='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_to_native_string_case_4():
    result = to_native_string(string='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_to_native_string_case_5():
    result = to_native_string(string='T', encoding='utf-8')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'
