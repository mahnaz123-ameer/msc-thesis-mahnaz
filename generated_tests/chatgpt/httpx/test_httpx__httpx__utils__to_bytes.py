from httpx._utils import to_bytes
import asyncio
import inspect


def test_to_bytes_case_1():
    result = to_bytes(value='hello')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bytes'


def test_to_bytes_case_2():
    result = to_bytes(value='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bytes'


def test_to_bytes_case_3():
    result = to_bytes(value='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bytes'
