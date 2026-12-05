from arrow.api import now
import asyncio
import inspect


def test_now_case_1():
    result = now()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Arrow'


def test_now_case_2():
    result = now(tz='EST')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Arrow'
