from httpx._main import print_help
import asyncio
import inspect


def test_print_help_case_1():
    result = print_help()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'
