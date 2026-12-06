from pydantic._internal._utils import get_first_not_none
import asyncio
import inspect


def test_get_first_not_none_case_1():
    result = get_first_not_none(a=None, b=None)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'
