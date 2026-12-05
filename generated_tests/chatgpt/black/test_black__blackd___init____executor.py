from blackd import executor
import asyncio
import inspect


def test_executor_case_1():
    result = executor()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'ProcessPoolExecutor'
