from flask.helpers import get_debug_flag
import asyncio
import inspect


def test_get_debug_flag_case_1():
    result = get_debug_flag()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
