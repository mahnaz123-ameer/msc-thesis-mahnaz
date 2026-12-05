from pydantic._internal._generics import get_args
import asyncio
import inspect


def test_get_args_case_1():
    result = get_args(v=None)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'
