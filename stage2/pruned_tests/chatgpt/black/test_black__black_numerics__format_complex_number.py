from black.numerics import format_complex_number
import asyncio
import inspect


def test_format_complex_number_case_1():
    result = format_complex_number(text='hello world')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_format_complex_number_case_2():
    result = format_complex_number(text='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'
