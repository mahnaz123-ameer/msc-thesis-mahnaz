from pydantic._internal._utils import is_valid_identifier
import asyncio
import inspect


def test_is_valid_identifier_case_1():
    result = is_valid_identifier(identifier='my_name')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_valid_identifier_case_2():
    result = is_valid_identifier(identifier='')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'


def test_is_valid_identifier_case_3():
    result = is_valid_identifier(identifier='__missing__')
    if inspect.isawaitable(result):
        result = asyncio.run(result)
    assert type(result).__name__ == 'bool'
