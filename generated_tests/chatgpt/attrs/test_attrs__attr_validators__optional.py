from attr.validators import optional
import asyncio
import inspect


def test_optional_case_1():
    result = optional(validator='sample')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_OptionalValidator'


def test_optional_case_2():
    result = optional(validator='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_OptionalValidator'


def test_optional_case_3():
    result = optional(validator='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_OptionalValidator'
