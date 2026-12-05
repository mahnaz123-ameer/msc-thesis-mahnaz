from attr.validators import ne
import asyncio
import inspect


def test_ne_case_1():
    result = ne(val='sample')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_NumberValidator'


def test_ne_case_2():
    result = ne(val='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_NumberValidator'


def test_ne_case_3():
    result = ne(val='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_NumberValidator'
