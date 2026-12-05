from pydantic.alias_generators import to_pascal
import asyncio
import inspect


def test_to_pascal_case_1():
    result = to_pascal(snake='snake_to_camel')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_to_pascal_case_2():
    result = to_pascal(snake='hello')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_to_pascal_case_3():
    result = to_pascal(snake='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


def test_to_pascal_case_4():
    result = to_pascal(snake='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'
