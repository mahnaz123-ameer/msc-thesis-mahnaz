from attr.validators import ge
import asyncio
import inspect


def test_ge_case_1():
    result = ge(val='sample')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_NumberValidator'




