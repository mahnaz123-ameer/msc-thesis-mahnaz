from rich._inspect import get_object_types_mro
import asyncio
import inspect


def test_get_object_types_mro_case_1():
    result = get_object_types_mro(obj=None)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'
