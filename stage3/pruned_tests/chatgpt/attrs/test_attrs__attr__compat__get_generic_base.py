from attr._compat import get_generic_base
import asyncio
import inspect


def test_get_generic_base_case_1():
    result = get_generic_base(cl='sample')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'




