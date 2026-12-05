from pydantic._internal._generics import get_origin
import asyncio
import inspect


def test_get_origin_case_1():
    result = get_origin(v=None)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'
