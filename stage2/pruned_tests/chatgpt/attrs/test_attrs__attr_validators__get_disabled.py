from attr.validators import get_disabled
import asyncio
import inspect


def test_get_disabled_case_1():
    result = get_disabled()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
