from pydantic._internal._typing_extra import annotated_type
import asyncio
import inspect


def test_annotated_type_case_1():
    result = annotated_type(None)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'NoneType'
