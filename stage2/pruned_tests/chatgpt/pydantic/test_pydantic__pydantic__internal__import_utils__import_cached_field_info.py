from pydantic._internal._import_utils import import_cached_field_info
import asyncio
import inspect


def test_import_cached_field_info_case_1():
    result = import_cached_field_info()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'type'
