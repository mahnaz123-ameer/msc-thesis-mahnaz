from attr.validators import set_disabled
import asyncio
import inspect


def test_set_disabled_case_1():
    result = set_disabled(disabled=False)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'


def test_set_disabled_case_2():
    result = set_disabled(disabled=True)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'
