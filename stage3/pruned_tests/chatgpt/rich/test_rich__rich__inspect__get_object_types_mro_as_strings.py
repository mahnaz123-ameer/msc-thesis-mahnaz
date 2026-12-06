from rich._inspect import get_object_types_mro_as_strings
import asyncio
import inspect


def test_get_object_types_mro_as_strings_case_1():
    result = get_object_types_mro_as_strings(obj='hi')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'list'
