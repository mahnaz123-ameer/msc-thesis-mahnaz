from pydantic._internal._utils import is_model_class
import asyncio
import inspect


def test_is_model_class_case_1():
    result = is_model_class(cls=None)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
