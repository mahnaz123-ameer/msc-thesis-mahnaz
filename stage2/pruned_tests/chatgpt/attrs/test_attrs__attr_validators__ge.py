from attr.validators import ge
import asyncio
import inspect


def test_ge_case_1():
    result = ge(val='sample')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_NumberValidator'


def test_ge_case_2():
    result = ge(val='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_NumberValidator'


def test_ge_case_3():
    result = ge(val='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_NumberValidator'
