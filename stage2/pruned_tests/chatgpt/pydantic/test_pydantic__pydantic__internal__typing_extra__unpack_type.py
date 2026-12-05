from pydantic._internal._typing_extra import unpack_type
import asyncio
import inspect


def test_unpack_type_case_1():
    result = unpack_type(None)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'
