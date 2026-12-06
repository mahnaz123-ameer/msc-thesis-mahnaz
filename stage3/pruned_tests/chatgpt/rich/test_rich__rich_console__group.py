from rich.console import group
import asyncio
import inspect


def test_group_case_1():
    result = group()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'function'


def test_group_case_2():
    result = group(fit=True)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'function'
