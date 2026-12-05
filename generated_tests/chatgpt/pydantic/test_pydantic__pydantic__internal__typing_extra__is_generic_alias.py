from pydantic._internal._typing_extra import is_generic_alias
import asyncio
import inspect


def test_is_generic_alias_case_1():
    result = is_generic_alias(None)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
