from black.schema import get_schema
import asyncio
import inspect


def test_get_schema_case_1():
    result = get_schema()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'dict'
