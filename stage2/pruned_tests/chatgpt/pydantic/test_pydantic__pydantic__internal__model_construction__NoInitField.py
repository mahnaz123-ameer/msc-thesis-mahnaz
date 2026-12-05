from pydantic._internal._model_construction import NoInitField
import asyncio
import inspect


def test_NoInitField_case_1():
    result = NoInitField()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'
