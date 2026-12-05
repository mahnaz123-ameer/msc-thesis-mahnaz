from attr.validators import lt
import asyncio
import inspect


def test_lt_case_1():
    result = lt(val='sample')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_NumberValidator'


def test_lt_case_2():
    result = lt(val='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_NumberValidator'


def test_lt_case_3():
    result = lt(val='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_NumberValidator'
