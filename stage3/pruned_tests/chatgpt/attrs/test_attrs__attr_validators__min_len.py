from attr.validators import min_len
import asyncio
import inspect


def test_min_len_case_1():
    result = min_len(length='sample')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_MinLengthValidator'




