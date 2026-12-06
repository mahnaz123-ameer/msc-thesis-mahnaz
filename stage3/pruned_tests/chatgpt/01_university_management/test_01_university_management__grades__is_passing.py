from grades import is_passing
import asyncio
import inspect


def test_is_passing_case_1():
    result = is_passing(marks=85)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'








