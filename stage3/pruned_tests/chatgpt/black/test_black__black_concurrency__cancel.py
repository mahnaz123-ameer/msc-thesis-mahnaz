from black.concurrency import cancel
import asyncio
import inspect


def test_cancel_case_1():
    result = cancel(tasks=[])
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'
