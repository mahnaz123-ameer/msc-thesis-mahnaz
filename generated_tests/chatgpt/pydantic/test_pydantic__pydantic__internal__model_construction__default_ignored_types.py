from pydantic._internal._model_construction import default_ignored_types
import asyncio
import inspect


def test_default_ignored_types_case_1():
    result = default_ignored_types()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'tuple'
