from pydantic.alias_generators import to_snake
import asyncio
import inspect


def test_to_snake_case_1():
    result = to_snake(camel='camel_to_snake')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_to_snake_case_2():
    result = to_snake(camel='hello')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_to_snake_case_3():
    result = to_snake(camel='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_to_snake_case_4():
    result = to_snake(camel='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'
