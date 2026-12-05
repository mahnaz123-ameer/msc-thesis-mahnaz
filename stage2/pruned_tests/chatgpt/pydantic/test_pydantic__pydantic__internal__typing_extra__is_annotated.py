from pydantic._internal._typing_extra import is_annotated
import asyncio
import inspect


def test_is_annotated_case_1():
    result = is_annotated(None)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
