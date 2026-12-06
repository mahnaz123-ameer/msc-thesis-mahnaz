from rich import reconfigure
import asyncio
import inspect


def test_reconfigure_case_1():
    result = reconfigure()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'
