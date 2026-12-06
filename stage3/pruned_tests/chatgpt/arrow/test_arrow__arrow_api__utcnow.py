from arrow.api import utcnow
import asyncio
import inspect


def test_utcnow_case_1():
    result = utcnow()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Arrow'
