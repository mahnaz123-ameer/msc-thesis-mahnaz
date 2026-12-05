from attr._next_gen import field
import asyncio
import inspect


def test_field_case_1():
    result = field()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_CountingAttr'


def test_field_case_2():
    result = field(default='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_CountingAttr'


def test_field_case_3():
    result = field(default='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_CountingAttr'


def test_field_case_4():
    result = field(validator=None)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_CountingAttr'


def test_field_case_5():
    result = field(validator='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_CountingAttr'
