from rich.filesize import decimal
import asyncio
import inspect


def test_decimal_case_1():
    result = decimal(size=0)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_decimal_case_2():
    result = decimal(size=1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_decimal_case_3():
    result = decimal(size=2)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_decimal_case_4():
    result = decimal(size=1000)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_decimal_case_5():
    result = decimal(size=1111)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'
