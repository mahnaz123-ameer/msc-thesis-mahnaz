from black.numerics import format_hex
import asyncio
import inspect


def test_format_hex_case_1():
    result = format_hex(text='hello world')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_format_hex_case_2():
    result = format_hex(text='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_format_hex_case_3():
    result = format_hex(text='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'
