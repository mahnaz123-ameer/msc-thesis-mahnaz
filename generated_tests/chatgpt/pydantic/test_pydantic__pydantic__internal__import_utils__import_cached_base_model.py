from pydantic._internal._import_utils import import_cached_base_model
import asyncio
import inspect


def test_import_cached_base_model_case_1():
    result = import_cached_base_model()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'ModelMetaclass'
