from black.numerics import format_hex
import asyncio
import inspect


def test_format_hex_case_1():
    result = format_hex(text='hello world')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'




