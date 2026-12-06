from pydantic.alias_generators import to_snake
import asyncio
import inspect


def test_to_snake_case_1():
    result = to_snake(camel='camel_to_snake')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'






