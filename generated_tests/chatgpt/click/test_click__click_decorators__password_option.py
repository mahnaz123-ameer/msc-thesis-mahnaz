from click.decorators import password_option
import asyncio
import inspect


def test_password_option_case_1():
    result = password_option()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'function'


def test_password_option_case_2():
    result = password_option('hello')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'function'


def test_password_option_case_3():
    result = password_option('hello', 'world')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'function'


def test_password_option_case_4():
    result = password_option(1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'function'


def test_password_option_case_5():
    result = password_option(__sample__=1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'function'
