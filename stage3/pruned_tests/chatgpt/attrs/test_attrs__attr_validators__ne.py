from attr.validators import ne
import asyncio
import inspect


def test_ne_case_1():
    result = ne(val='sample')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_NumberValidator'




