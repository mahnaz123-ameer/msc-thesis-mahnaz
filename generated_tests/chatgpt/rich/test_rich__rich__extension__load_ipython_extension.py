from rich._extension import load_ipython_extension
import asyncio
import inspect


def test_load_ipython_extension_case_1():
    result = load_ipython_extension(ip=None)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'
