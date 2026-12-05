from requests.hooks import default_hooks
import asyncio
import inspect


def test_default_hooks_case_1():
    result = default_hooks()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'dict'
