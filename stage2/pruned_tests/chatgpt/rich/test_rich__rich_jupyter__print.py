from rich.jupyter import print
import asyncio
import inspect


def test_print_case_1():
    result = print()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_print_case_2():
    result = print('hello')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_print_case_3():
    result = print('hello', 'world')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'
