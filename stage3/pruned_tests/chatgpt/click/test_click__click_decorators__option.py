from click.decorators import option
import asyncio
import inspect


def test_option_case_1():
    result = option()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'function'


def test_option_case_2():
    result = option('hello')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'function'


def test_option_case_3():
    result = option('hello', 'world')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'function'
