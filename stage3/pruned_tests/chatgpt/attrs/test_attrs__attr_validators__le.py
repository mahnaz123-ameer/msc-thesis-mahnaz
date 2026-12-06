from attr.validators import le
import asyncio
import inspect


def test_le_case_1():
    result = le(val='sample')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_NumberValidator'




