from grades import is_failing
import asyncio
import inspect


def test_is_failing_case_1():
    result = is_failing(marks=85)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'








