from pydantic.types import condate
import asyncio
import inspect


def test_condate_case_1():
    result = condate()
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_AnnotatedAlias'


def test_condate_case_2():
    result = condate(strict=None)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_AnnotatedAlias'


def test_condate_case_3():
    result = condate(strict=False)
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == '_AnnotatedAlias'
