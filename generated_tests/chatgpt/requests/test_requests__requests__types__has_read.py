from requests._types import has_read
import asyncio
import inspect


def test_has_read_case_1():
    result = has_read(obj=None)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
