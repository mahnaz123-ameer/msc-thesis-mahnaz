from pydantic._internal._generics import recursively_defined_type_refs
import asyncio
import inspect


def test_recursively_defined_type_refs_case_1():
    result = recursively_defined_type_refs()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'set'
