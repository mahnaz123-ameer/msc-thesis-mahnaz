from httpx._utils import unquote
import asyncio
import inspect


def test_unquote_case_1():
    result = unquote(value='hello')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'str'


