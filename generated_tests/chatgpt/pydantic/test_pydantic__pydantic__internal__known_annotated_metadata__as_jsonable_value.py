from pydantic._internal._known_annotated_metadata import as_jsonable_value
import asyncio
import inspect


def test_as_jsonable_value_case_1():
    result = as_jsonable_value(v=None)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'
