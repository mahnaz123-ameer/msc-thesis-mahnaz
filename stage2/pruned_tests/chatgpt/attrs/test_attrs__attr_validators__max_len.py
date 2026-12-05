from attr.validators import max_len
import asyncio
import inspect


def test_max_len_case_1():
    result = max_len(length='sample')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_MaxLengthValidator'


def test_max_len_case_2():
    result = max_len(length='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_MaxLengthValidator'


def test_max_len_case_3():
    result = max_len(length='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_MaxLengthValidator'
