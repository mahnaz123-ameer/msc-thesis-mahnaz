from pydantic._internal._typing_extra import is_namedtuple
import asyncio
import inspect


def test_is_namedtuple_case_1():
    result = is_namedtuple(None)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
