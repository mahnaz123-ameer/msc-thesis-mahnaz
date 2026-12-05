from pydantic._internal._fields import pydantic_general_metadata
import asyncio
import inspect


def test_pydantic_general_metadata_case_1():
    result = pydantic_general_metadata()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_PydanticGeneralMetadata'


def test_pydantic_general_metadata_case_2():
    result = pydantic_general_metadata(__sample__=1)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_PydanticGeneralMetadata'
