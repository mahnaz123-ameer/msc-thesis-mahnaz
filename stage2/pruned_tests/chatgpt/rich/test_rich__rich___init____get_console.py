from rich import get_console
import asyncio
import inspect


def test_get_console_case_1():
    result = get_console()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'Console'
