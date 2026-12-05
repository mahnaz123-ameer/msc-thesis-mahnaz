from attr.validators import le
import asyncio
import inspect


def test_le_case_1():
    result = le(val='sample')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_NumberValidator'


def test_le_case_2():
    result = le(val='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_NumberValidator'


def test_le_case_3():
    result = le(val='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_NumberValidator'
